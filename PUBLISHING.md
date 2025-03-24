# Publishing to PyPI

This guide explains how to build and publish the Tano Shield package to PyPI (Python Package Index).

## Prerequisites

1. Create a PyPI account at https://pypi.org/account/register/
2. Install required tools:
   ```bash
   pip install --upgrade pip
   pip install --upgrade build twine
   ```

## Building the Package

1. Navigate to the package directory:
   ```bash
   cd tano-shield-py
   ```

2. Clean previous builds:
   ```bash
   rm -rf build/ dist/ *.egg-info/
   ```

3. Build the package:
   ```bash
   python -m build
   ```

   This will create both source distribution (`.tar.gz`) and wheel (`.whl`) files in the `dist/` directory.

## Testing the Package Locally

Before publishing to PyPI, you can test the package locally:

```bash
pip install --force-reinstall dist/*.whl
```

Try importing and using the package to ensure it works correctly:

```python
from tano_shield import TanoShield
# Test basic functionality
```

## Publishing to TestPyPI (Recommended First Step)

TestPyPI is a separate instance of the Python Package Index that allows you to test your package without affecting the real index.

1. Register an account on TestPyPI: https://test.pypi.org/account/register/

2. Create an API token:
   - Go to your account settings on TestPyPI
   - Navigate to the "API tokens" section
   - Create a new token with the scope "Upload to project"
   - Save this token securely as it won't be shown again

3. Upload to TestPyPI:
   ```bash
   python -m twine upload --repository testpypi dist/*
   ```
   
   Or use our script:
   ```bash
   ./publish_to_pypi.sh
   ```
   
   When prompted, enter your API token.

4. Install from TestPyPI to verify:
   ```bash
   pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ tano-shield
   ```

### Troubleshooting 403 Forbidden Errors

If you encounter a 403 Forbidden error when uploading to TestPyPI or PyPI, it could be due to:

1. **Package name already taken**: The name "tano-shield" might already be registered by someone else.
   - Solution: Change the package name in both `setup.py` and `pyproject.toml` (e.g., to "tano-shield-yourname")

2. **Version already exists**: You cannot upload the same version twice.
   - Solution: Increment the version number in both `setup.py` and `pyproject.toml`

3. **API token issues**: Your token might not have the correct permissions.
   - Solution: Create a new token with the "Upload to project" scope

4. **Account verification**: Your account might need verification.
   - Solution: Check your email for verification links or contact TestPyPI/PyPI support

## Publishing to PyPI

Once you've tested on TestPyPI and everything works correctly, you can publish to the real PyPI:

1. Upload to PyPI:
   ```bash
   python -m twine upload dist/*
   ```

2. You'll be prompted for your PyPI username and password.

3. After successful upload, users can install your package with:
   ```bash
   pip install tano-shield
   ```

## Updating the Package

To update the package with a new version:

1. Update the version number in both `setup.py` and `pyproject.toml`.

2. Update the changelog or release notes if applicable.

3. Build and upload the new version following the steps above.

## Automated Release Process

We've implemented a comprehensive automated release process using GitHub Actions and helper scripts.

### Release Helper Script

A Python script is provided to automate the release process:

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

### GitHub Actions Workflows

We have set up several GitHub Actions workflows to automate the release process:

1. **Python Package Workflow** (`.github/workflows/python-package.yml`):
   - Runs tests on multiple Python versions
   - Builds the package
   - Publishes to TestPyPI on pushes to main
   - Publishes to PyPI when a tag is pushed

2. **Release Workflow** (`.github/workflows/release.yml`):
   - Creates a GitHub Release when a tag is pushed
   - Extracts release notes from CHANGELOG.md
   - Adds installation instructions to the release

### Setting Up GitHub Secrets

For the workflows to function properly, you need to add the following secrets to your GitHub repository:

1. Go to your repository on GitHub
2. Navigate to Settings > Secrets and variables > Actions
3. Add the following secrets:
   - `PYPI_USERNAME`: Your PyPI username or `__token__` if using API token
   - `PYPI_PASSWORD`: Your PyPI password or API token
   - `TEST_PYPI_USERNAME`: Your TestPyPI username or `__token__` if using API token
   - `TEST_PYPI_PASSWORD`: Your TestPyPI password or API token

### Code Quality Tools

We've also set up pre-commit hooks to ensure code quality and consistency:

1. Install pre-commit:
   ```bash
   pip install pre-commit
   pre-commit install
   ```

2. The pre-commit hooks will:
   - Format code with black
   - Sort imports with isort
   - Check for linting issues with flake8
   - Ensure version consistency between files
   - Check for common issues like trailing whitespace

### Dependabot Configuration

We've configured Dependabot to automatically update dependencies:
- GitHub Actions dependencies are checked weekly
- Python dependencies are checked weekly
- Pull requests are created automatically for updates

## Additional Resources

- [Packaging Python Projects](https://packaging.python.org/tutorials/packaging-projects/)
- [PyPI Publishing Documentation](https://pypi.org/help/#publishing)
- [Twine Documentation](https://twine.readthedocs.io/en/latest/)