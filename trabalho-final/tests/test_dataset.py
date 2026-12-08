"""Synthetic tests for the read-only CSV structural auditor."""

import hashlib
import json

import pytest

from scripts.audit_dataset import audit_bytes, verify_bytes, write_reports


def test_integrity_accepts_expected_bytes():
    content = b"a,b\n1,2\n"
    sha256 = hashlib.sha256(content).hexdigest()
    blob = hashlib.sha1(
        f"blob {len(content)}\0".encode() + content, usedforsecurity=False
    ).hexdigest()
    result = verify_bytes(content, len(content), sha256, blob)
    assert result["sha256"] == sha256


def test_integrity_rejects_mismatch():
    with pytest.raises(ValueError, match="identity mismatch"):
        verify_bytes(b"altered")


def test_logical_rows_with_quoted_newlines_and_commas():
    report = audit_bytes(b'id,dialogue\n1,"hello,\nworld"\n2,bye\n')
    assert report["rows"] == 2
    assert report["columns"] == 2


def test_missingness_distinguishes_lexical_states():
    report = audit_bytes(b'id,pre_belief\n1,\n2," "\n3,NA\n4,0\n5,100\n')
    profile = report["schema"][1]
    assert profile["empty_cells"] == 1
    assert profile["whitespace_only_cells"] == 1
    assert profile["possible_missing_marker_cells"] == 1
    assert profile["finite_numeric_cells"] == 2
    assert profile["blank_total"] == 2


def test_exact_duplicate_rows_are_counted_not_removed():
    report = audit_bytes(b'a,b\n1,x\n1,x\n1,x\n1,y\n')
    assert report["rows"] == 4
    assert report["duplicate_row_groups"] == 1
    assert report["duplicate_rows_beyond_first"] == 2


def test_duplicate_headers_are_rejected():
    with pytest.raises(ValueError, match="Duplicate column names"):
        audit_bytes(b'a,a\n1,2\n')


def test_ragged_rows_are_rejected():
    with pytest.raises(ValueError, match="Inconsistent field count"):
        audit_bytes(b'a,b\n1\n')


def test_candidate_range_is_provisional():
    report = audit_bytes(b'beforeBeliefConfidence\n0\n100\n101\n-1\ninvalid\n')
    profile = report["schema"][0]
    assert profile["finite_numeric_cells"] == 4
    assert profile["other_nonblank_nonmarker_cells"] == 1
    assert profile["candidate_range_check"]["numeric_outside_range"] == 2
    assert profile["candidate_range_check"]["numeric_min"] is None


def test_reports_do_not_export_cell_contents(tmp_path):
    content = b'id,dialogue\nsecret-id,private-transcript\n'
    report = audit_bytes(content)
    write_reports(report, tmp_path)
    assert {file.name for file in tmp_path.iterdir()} == {
        "structural_audit.json", "schema.csv", "missing_values.csv", "quality_summary.md"
    }
    for file in tmp_path.iterdir():
        text = file.read_text(encoding="utf-8")
        assert "secret-id" not in text
        assert "private-transcript" not in text
    assert json.loads((tmp_path / "structural_audit.json").read_text())["rows"] == 1


def test_empty_header_is_rejected():
    with pytest.raises(ValueError, match="header"):
        audit_bytes(b'\n')
