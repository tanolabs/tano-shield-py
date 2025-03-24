#!/usr/bin/env python3
"""
Script to check version consistency between pyproject.toml and setup.py.
Used as a pre-commit hook to ensure versions are in sync.
"""

import re
import sys
from pathlib import Path


def extract_version_from_pyproject():
    """Extract version from pyproject.toml."""
    pyproject_path = Path("pyproject.toml")
    if not pyproject_path.exists():
        print("pyproject.toml not found")
        return None

    with open(pyproject_path, "r") as f:
        content = f.read()

    # Look for version in pyproject.toml
    match = re.search(r'version\s*=\s*"([^"]+)"', content)
    if match:
        return match.group(1)
    else:
        print("Version not found in pyproject.toml")
        return None


def extract_version_from_setup():
    """Extract version from setup.py."""
    setup_path = Path("setup.py")
    if not setup_path.exists():
        print("setup.py not found")
        return None

    with open(setup_path, "r") as f:
        content = f.read()

    # Look for version in setup.py
    match = re.search(r'version\s*=\s*"([^"]+)"', content)
    if match:
        return match.group(1)
    else:
        print("Version not found in setup.py")
        return None


def main():
    """Main function to check version consistency."""
    pyproject_version = extract_version_from_pyproject()
    setup_version = extract_version_from_setup()

    if pyproject_version is None or setup_version is None:
        print("Failed to extract versions")
        sys.exit(1)

    if pyproject_version != setup_version:
        print(
            f"Version mismatch: pyproject.toml ({pyproject_version}) != "
            f"setup.py ({setup_version})"
        )
        sys.exit(1)
    else:
        print(f"Versions match: {pyproject_version}")
        sys.exit(0)


if __name__ == "__main__":
    main()