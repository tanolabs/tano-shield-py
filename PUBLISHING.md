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

## Automating with GitHub Actions (Optional)

You can automate the publishing process using GitHub Actions. Create a workflow file at `.github/workflows/publish.yml`:

```yaml
name: Publish to PyPI

on:
  release:
    types: [created]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.x'
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install build twine
    - name: Build and publish
      env:
        TWINE_USERNAME: ${{ secrets.PYPI_USERNAME }}
        TWINE_PASSWORD: ${{ secrets.PYPI_PASSWORD }}
      run: |
        python -m build
        twine upload dist/*
```

With this workflow, creating a new release on GitHub will automatically build and publish the package to PyPI.

## Additional Resources

- [Packaging Python Projects](https://packaging.python.org/tutorials/packaging-projects/)
- [PyPI Publishing Documentation](https://pypi.org/help/#publishing)
- [Twine Documentation](https://twine.readthedocs.io/en/latest/)