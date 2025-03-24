# Scripts Directory

This directory contains utility scripts for the tano-shield package development and release process.

## Available Scripts

### `release.py`

A helper script for automating the release process.

**Usage:**
```bash
# To create a new patch release (0.1.0 -> 0.1.1)
python scripts/release.py patch

# To create a new minor release (0.1.0 -> 0.2.0)
python scripts/release.py minor

# To create a new major release (0.1.0 -> 1.0.0)
python scripts/release.py major
```

This script will:
1. Update the version in both `pyproject.toml` and `setup.py`
2. Add a new version entry to `CHANGELOG.md`
3. Commit the changes
4. Create a git tag for the release

After running the script, you'll need to push the changes and tag:
```bash
git push origin main && git push origin v0.1.1
```

### `check_version_consistency.py`

A script used by the pre-commit hook to ensure version consistency between `pyproject.toml` and `setup.py`.

**Usage:**
This script is automatically run by the pre-commit hook when you commit changes to `pyproject.toml` or `setup.py`. It can also be run manually:

```bash
python scripts/check_version_consistency.py
```

## Adding New Scripts

When adding new scripts to this directory:

1. Make them executable:
   ```bash
   chmod +x scripts/your_script.py
   ```

2. Add a shebang line at the top:
   ```python
   #!/usr/bin/env python3
   ```

3. Document the script in this README.md file