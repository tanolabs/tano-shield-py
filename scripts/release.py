#!/usr/bin/env python3
"""
Release helper script for tano-shield.

This script automates the release process by:
1. Updating version numbers in pyproject.toml and setup.py
2. Adding a new version entry to CHANGELOG.md
3. Committing the changes
4. Creating and pushing a git tag

Usage:
    python scripts/release.py [major|minor|patch]
"""

import argparse
import datetime
import os
import re
import subprocess
import sys
from pathlib import Path


def update_version_in_file(file_path, current_version, new_version):
    """Update version in a file."""
    with open(file_path, "r") as f:
        content = f.read()

    # Replace version
    updated_content = re.sub(
        r'version\s*=\s*"' + re.escape(current_version) + r'"',
        f'version="{new_version}"',
        content,
    )

    with open(file_path, "w") as f:
        f.write(updated_content)

    return updated_content != content


def get_current_version():
    """Get current version from pyproject.toml."""
    with open("pyproject.toml", "r") as f:
        content = f.read()

    match = re.search(r'version\s*=\s*"([^"]+)"', content)
    if match:
        return match.group(1)
    else:
        print("Error: Could not find version in pyproject.toml")
        sys.exit(1)


def bump_version(current_version, bump_type):
    """Bump version according to semver."""
    major, minor, patch = map(int, current_version.split("."))

    if bump_type == "major":
        return f"{major + 1}.0.0"
    elif bump_type == "minor":
        return f"{major}.{minor + 1}.0"
    elif bump_type == "patch":
        return f"{major}.{minor}.{patch + 1}"
    else:
        print(f"Error: Unknown bump type: {bump_type}")
        sys.exit(1)


def update_changelog(current_version, new_version):
    """Update CHANGELOG.md with new version entry."""
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    new_entry = f"""## [{new_version}] - {today}

### Added
- 

### Changed
- 

### Fixed
- 

"""
    with open("CHANGELOG.md", "r") as f:
        content = f.read()

    # Find the position to insert the new entry (after the header)
    header_match = re.search(r"# Changelog.*?(\n\n|\n##)", content, re.DOTALL)
    if header_match:
        insert_pos = header_match.end() - len(header_match.group(1))
        updated_content = (
            content[:insert_pos] + "\n" + new_entry + content[insert_pos:]
        )

        with open("CHANGELOG.md", "w") as f:
            f.write(updated_content)
        return True
    else:
        print("Error: Could not find position to insert new changelog entry")
        return False


def commit_and_tag(new_version):
    """Commit changes and create a tag."""
    try:
        # Check if there are changes to commit
        status = subprocess.run(
            ["git", "status", "--porcelain"],
            check=True,
            capture_output=True,
            text=True,
        )
        if not status.stdout.strip():
            print("No changes to commit")
            return False

        # Commit changes
        subprocess.run(
            ["git", "add", "pyproject.toml", "setup.py", "CHANGELOG.md"],
            check=True,
        )
        subprocess.run(
            ["git", "commit", "-m", f"Release v{new_version}"],
            check=True,
        )

        # Create tag
        subprocess.run(
            ["git", "tag", "-a", f"v{new_version}", "-m", f"Release v{new_version}"],
            check=True,
        )

        print(f"Changes committed and tag v{new_version} created")
        print("\nTo push the changes and tag, run:")
        print(f"  git push origin main && git push origin v{new_version}")

        return True
    except subprocess.CalledProcessError as e:
        print(f"Error during git operations: {e}")
        return False


def main():
    """Main function."""
    parser = argparse.ArgumentParser(description="Release helper for tano-shield")
    parser.add_argument(
        "bump_type",
        choices=["major", "minor", "patch"],
        help="Type of version bump",
    )
    args = parser.parse_args()

    # Check if we're in the project root
    if not os.path.exists("pyproject.toml") or not os.path.exists("setup.py"):
        print("Error: Run this script from the project root directory")
        sys.exit(1)

    current_version = get_current_version()
    new_version = bump_version(current_version, args.bump_type)

    print(f"Current version: {current_version}")
    print(f"New version: {new_version}")

    # Update version in files
    updated_pyproject = update_version_in_file(
        "pyproject.toml", current_version, new_version
    )
    updated_setup = update_version_in_file("setup.py", current_version, new_version)

    # Update changelog
    updated_changelog = update_changelog(current_version, new_version)

    if updated_pyproject and updated_setup:
        print("Version updated in pyproject.toml and setup.py")
    else:
        print("Error: Failed to update version in one or more files")
        sys.exit(1)

    if updated_changelog:
        print("CHANGELOG.md updated with new version entry")
        print("Please edit CHANGELOG.md to add your release notes")
    else:
        print("Error: Failed to update CHANGELOG.md")
        sys.exit(1)

    # Ask for confirmation before committing
    response = input("\nCommit changes and create tag? [y/N] ")
    if response.lower() == "y":
        if commit_and_tag(new_version):
            print("\nRelease preparation complete!")
        else:
            print("\nFailed to commit changes and create tag")
            sys.exit(1)
    else:
        print("\nChanges made but not committed. Review and commit manually.")


if __name__ == "__main__":
    main()