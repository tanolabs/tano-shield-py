#!/bin/bash
# Script to publish the Tano Shield package to PyPI

# Ensure we're in the correct directory
cd "$(dirname "$0")"

# Check if twine is installed
if ! command -v twine &> /dev/null; then
    echo "Error: twine is not installed. Please install it with 'pip install twine'."
    exit 1
fi

# Clean up previous builds
rm -rf build/ dist/ *.egg-info/

# Build the package
echo "Building the package..."
python -m pip install --upgrade pip
python -m pip install --upgrade build
python -m build

# Ask if the user wants to publish to TestPyPI or PyPI
echo ""
echo "Where do you want to publish the package?"
echo "1) TestPyPI (recommended for testing)"
echo "2) PyPI (production)"
read -p "Enter your choice (1 or 2): " choice

if [ "$choice" = "1" ]; then
    echo ""
    echo "Publishing to TestPyPI..."
    echo "Note: If you get a 403 Forbidden error, it could be due to:"
    echo "  - The package name 'tano-shield' might already be taken on TestPyPI"
    echo "  - The version number might already exist on TestPyPI"
    echo "  - Your API token might not have the correct permissions"
    echo ""
    echo "You can try:"
    echo "  - Changing the package name in setup.py and pyproject.toml (e.g., to 'tano-shield-yourname')"
    echo "  - Incrementing the version number in setup.py and pyproject.toml"
    echo "  - Creating a new API token with the correct scope"
    echo ""
    
    # Try to upload with verbose output to see more details
    python -m twine upload --repository testpypi dist/* --verbose
    
    # Check if the upload was successful
    if [ $? -eq 0 ]; then
        echo ""
        echo "Package published to TestPyPI!"
        echo "You can install it with:"
        echo "pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ tano-shield"
    else
        echo ""
        echo "Upload to TestPyPI failed. Please check the error message above."
    fi
elif [ "$choice" = "2" ]; then
    echo ""
    echo "Publishing to PyPI..."
    echo "Note: If you get a 403 Forbidden error, it could be due to:"
    echo "  - The package name 'tano-shield' might already be taken on PyPI"
    echo "  - The version number might already exist on PyPI"
    echo "  - Your API token might not have the correct permissions"
    echo ""
    
    # Try to upload with verbose output to see more details
    python -m twine upload dist/* --verbose
    
    # Check if the upload was successful
    if [ $? -eq 0 ]; then
        echo ""
        echo "Package published to PyPI!"
        echo "Users can install it with:"
        echo "pip install tano-shield"
    else
        echo ""
        echo "Upload to PyPI failed. Please check the error message above."
    fi
else
    echo ""
    echo "Invalid choice. Exiting without publishing."
    exit 1
fi

echo ""
echo "Done!"