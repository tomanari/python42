#!/usr/bin/env python3
import os
import site
import sys


def is_virtual_environment() -> bool:
    """Return True when Python is running inside a virtual environment."""
    return sys.prefix != sys.base_prefix


def show_environment() -> None:
    """Display information about the active Python environment."""
    print("LABORATORY STATUS: Checking the Python environment...\n")
    print(f"Current Python: {sys.executable}")

    if is_virtual_environment():
        environment_path = sys.prefix
        environment_name = os.path.basename(environment_path)
        print("Virtual Environment: Detected")
        print(f"Environment Name: {environment_name}")
        print(f"Environment Path: {environment_path}")
        print("\nSUCCESS: You are working in an isolated environment!")
        print("Safe to install packages without affecting the global Python.")
    else:
        print("Virtual Environment: None detected")
        print("\nWARNING: You are using the global Python environment.")
        print("Packages installed here may affect other projects.")
        print("\nTo create and activate a virtual environment, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate  # Unix")
        print("lab_env\\Scripts\\activate  # Windows")

    print("\nPackage locations:")
    if os.name == "nt":
        global_packages = os.path.join(sys.base_prefix, "Lib", "site-packages")
    else:
        python_version = (
            f"python{sys.version_info.major}.{sys.version_info.minor}"
        )
        global_packages = os.path.join(
            sys.base_prefix, "lib", python_version, "site-packages"
        )
    print(f"Global package location: {global_packages}")

    print("Active package locations:")
    for path in site.getsitepackages():
        print(f"  {path}")

    print("User package location:")
    print(f"  {site.getusersitepackages()}")


if __name__ == "__main__":
    show_environment()
