# Quick Start Guide

## Development Installation

Clone the repository:
```bash
git clone https://github.com/danielilievskii/vezilka-schemas
cd vezilka-schemas
```

Install in editable mode with dev dependencies:
```bash
pip install -e .[dev]
```

## Testing

Run tests with pytest:
```bash
pytest tests/ -v
```

Expected output:
```
test_models.py::TestRecordMeta::test_create_minimal_meta PASSED
test_models.py::TestRecordMeta::test_create_full_meta PASSED
test_models.py::TestScrapedRecord::test_create_valid_record PASSED
test_models.py::TestScrapedRecord::test_empty_text_validation PASSED
test_models.py::TestScrapedRecord::test_empty_id_validation PASSED
test_models.py::TestScrapedRecord::test_to_dict PASSED
test_models.py::TestScrapedRecord::test_from_dict PASSED
```

## Publishing to PyPI

### Prerequisites

1. Create accounts on:
   - PyPI: https://pypi.org/account/register/
   - TestPyPI (optional, for testing): https://test.pypi.org/account/register/

2. Install build tools:
```bash
pip install build twine
```

### Step 1: Build the Package

```bash
cd vezilka-schemas
python -m build
```

This creates two files in the `dist/` directory:
- `vezilka_schemas-0.1.0.tar.gz` (source distribution)
- `vezilka_schemas-0.1.0-py3-none-any.whl` (wheel distribution)

### Step 2: Test Upload (Optional)

```bash
python -m twine upload --repository testpypi dist/*
```

Install from TestPyPI to test:
```bash
pip install --index-url https://test.pypi.org/simple/ vezilka-schemas
```

### Step 3: Upload to PyPI

```bash
python -m twine upload dist/*
```

#### Using API Tokens

Instead of username/password, use API tokens:

1. Generate a token at https://pypi.org/manage/account/token/
2. Create `~/.pypirc`:

```ini
[pypi]
username = __token__
password = pypi-your-api-token-here
```

### Step 4: Verify

```bash
pip install vezilka-schemas
```

## Version Updates

When releasing a new version:

1. Update version in both:
   - `pyproject.toml` ([project] version)
   - `__init__.py` (__version__)

2. Rebuild and upload:
```bash
rm -rf dist/
python -m build
python -m twine upload dist/*
```

