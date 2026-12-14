# T05-P01: Signup Form Validators

## Problem Statement

Create a reusable validation module containing email and password validation
functions. Import these functions into the signup module and return a combined
validation result.

## Password Requirements

- At least 8 characters
- At least one uppercase letter
- At least one digit
- At least one symbol

## Concepts Used

- Python modules
- Import statements
- Reusable functions
- Regular expressions
- Module organization
- Type hints
- TypedDict

## Project Structure

```text
t05-p01-signup-form-validators/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── signup_validation/
        ├── __init__.py
        ├── validators.py
        └── signup.py