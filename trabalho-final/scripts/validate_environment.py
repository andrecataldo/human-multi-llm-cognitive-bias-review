"""Validação funcional do ambiente computacional.

Projeto: Comunicação Científica - PPGI/UNIRIO
Atividade: TF-A0.6.6
"""

import importlib
import platform
import sys
from importlib.metadata import version

PACKAGES = [
    "pandas",
    "numpy",
    "scipy",
    "statsmodels",
    "matplotlib",
    "seaborn",
    "jupyterlab",
    "ipykernel",
    "pytest",
    "ruff",
]


def main():
    """Executa a validação das dependências."""

    print("=" * 60)
    print("CC - VALIDACAO DO AMBIENTE COMPUTACIONAL")
    print("=" * 60)

    print(f"Python: {platform.python_version()}")
    print(f"Platform: {platform.platform()}")
    print(f"Executable: {sys.executable}")
    print()

    failures = []

    for package in PACKAGES:
        try:
            installed_version = version(package)
            importlib.import_module(package)

            print(f"[OK] {package:<15} {installed_version}")

        except (ImportError, OSError, RuntimeError, ValueError) as exc:
            failures.append(package)
            print(f"[FAIL] {package}: {exc}")

    print()
    print("=" * 60)
    print(f"Packages checked: {len(PACKAGES)}")
    print(f"Packages approved: {len(PACKAGES) - len(failures)}")
    print(f"Packages failed: {len(failures)}")

    if failures:
        print("STATUS: FAILED")
        return 1

    print("STATUS: SUCCESS")
    print("=" * 60)

    return 0


if __name__ == "__main__":
    sys.exit(main())
