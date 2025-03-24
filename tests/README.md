# Tano Shield Tests

This directory contains tests for the Tano Shield Python package.

## Running Tests

To run the tests, use the following command from the root directory:

```bash
python -m unittest discover tests
```

Or with pytest:

```bash
pytest tests/
```

## Test Coverage

The tests cover the following components:

- TanoShield main client
- FirewallClient
- PIIClient
- Error handling

## Writing New Tests

When adding new functionality to the package, please add corresponding tests to maintain code quality and prevent regressions.