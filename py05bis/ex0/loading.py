#!/usr/bin/env python3
import importlib
from importlib import metadata


def check_dependency(package_name: str, description: str) -> bool:
    """Import a dependency and display its installed version."""
    try:
        importlib.import_module(package_name)
        version = metadata.version(package_name)
        print(f"[OK] {package_name} ({version}) - {description}")
        return True
    except (ImportError, metadata.PackageNotFoundError):
        print(f"[MISSING] {package_name} is not installed.")
        print(f"  pip:    pip install {package_name}")
        print(f"  Poetry: poetry add {package_name}")
        return False


def main() -> None:
    """Check the external packages required by this exercise."""
    print("REAGENT STATUS: Loading reagents...\n")
    print("Checking dependencies:")

    pandas_ready = check_dependency("pandas", "Data manipulation ready")
    numpy_ready = check_dependency("numpy", "Numerical computation ready")

    print("\npip vs Poetry:")
    print("  requirements.txt lists packages for pip to install.")
    print("  pyproject.toml declares project dependencies for Poetry.")
    print("  poetry.lock records resolved versions for repeatable installs.")

    if pandas_ready and numpy_ready:
        print("\nAll reagents present and accounted for.")
    else:
        print("\nSome reagents are missing.")
        print("Install them using the commands shown above.")


if __name__ == "__main__":
    main()
