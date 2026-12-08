"""TF-A3.2.3: read-only structural audit of the pinned PUPPET CSV."""

import csv
import hashlib
import io
import json
import math
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILENAME = "hidden_puppet_master_dataset.csv"
EXPECTED_SIZE = 8_580_267
EXPECTED_SHA256 = "6f5ac1b28de08c302abad8f25b2451df36d74006ab9b15e6dac6691722c0841d"
EXPECTED_BLOB = "32adb15c0d8088d0b69a4f17abd47d41d2f79aee"
MISSING_MARKERS = frozenset({"na", "n/a", "nan", "null", "none", "missing"})
# Hypothetical ranges for candidate fields; not a validated data dictionary.
CANDIDATE_RANGES = {
    "prebelief": (0, 100),
    "postbelief": (0, 100),
    "beforebelief": (0, 100),
    "afterbelief": (0, 100),
    "beforebeliefconfidence": (0, 100),
    "afterbeliefconfidence": (0, 100),
    "prebeliefconfidence": (0, 100),
    "postbeliefconfidence": (0, 100),
    "beliefdelta": (-100, 100),
    "absbeliefdelta": (0, 100),
}


def verify_bytes(content, expected_size=EXPECTED_SIZE,
                 expected_sha256=EXPECTED_SHA256, expected_blob=EXPECTED_BLOB):
    """Check all three expected identities before decoding the CSV."""
    size = len(content)
    sha256 = hashlib.sha256(content).hexdigest()
    blob = hashlib.sha1(
        f"blob {size}\0".encode() + content, usedforsecurity=False
    ).hexdigest()
    if (size, sha256, blob) != (expected_size, expected_sha256, expected_blob):
        raise ValueError("Dataset identity mismatch; audit aborted.")
    return {"size_bytes": size, "sha256": sha256, "git_blob_sha1": blob}


def read_csv(content):
    """Read logical CSV records, preserving field text and embedded newlines."""
    previous_limit = csv.field_size_limit()
    try:
        csv.field_size_limit(max(previous_limit, len(content)))
        reader = csv.reader(
            io.StringIO(content.decode("utf-8-sig"), newline=""), strict=True
        )
        header = next(reader, None)
        if not header or any(not name.strip() for name in header):
            raise ValueError("Missing or empty CSV header.")
        if len(set(header)) != len(header):
            raise ValueError("Duplicate column names; audit aborted.")
        rows = []
        for row in reader:
            if len(row) != len(header):
                raise ValueError(
                    f"Inconsistent field count at physical line {reader.line_num}."
                )
            rows.append(tuple(row))
        return header, rows
    finally:
        csv.field_size_limit(previous_limit)


def normalized_name(name):
    """Normalize headers for candidate-name matching only."""
    return "".join(char for char in name.casefold() if char.isalnum())


def finite_number(value):
    """Return a finite float or None; never include values in exceptions."""
    try:
        number = float(value)
    except (ValueError, OverflowError):
        return None
    return number if math.isfinite(number) else None


def column_profile(name, values):
    """Summarize lexical structure without exporting cell contents."""
    empty = sum(value == "" for value in values)
    whitespace = sum(value != "" and not value.strip() for value in values)
    markers = sum(value.strip().casefold() in MISSING_MARKERS for value in values)
    other = [value for value in values
             if value.strip() and value.strip().casefold() not in MISSING_MARKERS]
    numeric = [number for value in other if (number := finite_number(value)) is not None]
    count = len(values)
    nonblank = count - empty - whitespace
    profile = {
        "column": name,
        "rows": count,
        "empty_cells": empty,
        "whitespace_only_cells": whitespace,
        "blank_total": empty + whitespace,
        "blank_pct": round(100 * (empty + whitespace) / count, 6) if count else None,
        "possible_missing_marker_cells": markers,
        "distinct_nonblank_raw_values": len({value for value in values if value.strip()}),
        "nonblank_cells": nonblank,
        "finite_numeric_cells": len(numeric),
        "other_nonblank_nonmarker_cells": len(other) - len(numeric),
        "candidate_range_check": None,
    }
    bounds = CANDIDATE_RANGES.get(normalized_name(name))
    if bounds is not None:
        lower, upper = bounds
        profile["candidate_range_check"] = {
            "hypothetical_lower": lower,
            "hypothetical_upper": upper,
            "numeric_outside_range": sum(not lower <= value <= upper for value in numeric),
            "numeric_min": min(numeric) if len(numeric) >= 10 else None,
            "numeric_max": max(numeric) if len(numeric) >= 10 else None,
        }
    return profile


def audit_bytes(content):
    """Produce aggregate structural diagnostics; no exclusions or imputations."""
    header, rows = read_csv(content)
    multiplicities = Counter(rows)
    duplicate_groups = sum(count > 1 for count in multiplicities.values())
    schema = [column_profile(name, [row[index] for row in rows])
              for index, name in enumerate(header)]
    return {
        "rows": len(rows),
        "columns": len(header),
        "distinct_complete_rows": len(multiplicities),
        "duplicate_row_groups": duplicate_groups,
        "duplicate_rows_beyond_first": len(rows) - len(multiplicities),
        "columns_with_blank_cells": sum(item["blank_total"] > 0 for item in schema),
        "columns_with_possible_missing_markers": sum(
            item["possible_missing_marker_cells"] > 0 for item in schema
        ),
        "total_blank_cells": sum(item["blank_total"] for item in schema),
        "schema": schema,
    }


def write_csv(path, rows, fields):
    """Write aggregate schema/missingness data, excluding nested fields."""
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def write_reports(report, output):
    """Regenerate only the four named local reports."""
    output.mkdir(parents=True, exist_ok=True)
    schema = report["schema"]
    (output / "structural_audit.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    schema_fields = [key for key in schema[0] if key != "candidate_range_check"]
    write_csv(output / "schema.csv", schema, schema_fields)
    write_csv(output / "missing_values.csv", schema, [
        "column", "rows", "empty_cells", "whitespace_only_cells", "blank_total",
        "blank_pct", "possible_missing_marker_cells",
    ])
    lines = [
        "# TF-A3.2.3 — Structural audit (local, not approved for publication)",
        "", f"- Logical data rows: {report['rows']}",
        f"- Columns: {report['columns']}",
        f"- Exact duplicate rows beyond first: {report['duplicate_rows_beyond_first']}",
        f"- Exact duplicate groups: {report['duplicate_row_groups']}",
        f"- Columns with blanks: {report['columns_with_blank_cells']}",
        f"- Total blank cells: {report['total_blank_cells']}",
        f"- Columns with possible missing markers: {report['columns_with_possible_missing_markers']}",
        "", "Rows do not establish participant counts. Blank/marker counts are lexical,",
        "not validated missingness. No rows were excluded or imputed. Candidate ranges",
        "are provisional and require the authors' codebook. No individual values are exported.",
    ]
    (output / "quality_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    """Audit the pinned file and print only structural aggregate counts."""
    source = ROOT / "data" / "raw" / FILENAME
    content = source.read_bytes()
    identity = verify_bytes(content)
    report = audit_bytes(content)
    report["identity"] = identity
    report["source_filename"] = FILENAME
    write_reports(report, ROOT / "results" / "audit")
    print("TF-A3.2.3 - STRUCTURAL AUDIT")
    print(f"SHA-256: {identity['sha256']}")
    for key in ("rows", "columns", "duplicate_row_groups", "duplicate_rows_beyond_first",
                "columns_with_blank_cells", "total_blank_cells",
                "columns_with_possible_missing_markers"):
        print(f"{key}: {report[key]}")
    print("Candidate fields found (names and aggregate counts only):")
    for item in report["schema"]:
        check = item["candidate_range_check"]
        if check is not None:
            print(f"  {item['column']}: blank={item['blank_total']}, "
                  f"markers={item['possible_missing_marker_cells']}, "
                  f"numeric={item['finite_numeric_cells']}, "
                  f"outside_candidate_range={check['numeric_outside_range']}")
    print("Reports: results/audit/")
    print("STATUS: SUCCESS (structural audit only)")


if __name__ == "__main__":
    main()
