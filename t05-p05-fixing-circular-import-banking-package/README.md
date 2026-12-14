# T05-P05: Fixing a Circular Import in a Banking Package

## Problem Statement

A banking package has a circular dependency:
- bank.accounts imports bank.transactions.
- bank.transactions imports bank.accounts.

Reproduce the ImportError and fix it using two approaches.

## Solution A: Shared Types

Extract the Transaction dataclass into bank/types.py.
Both account and transaction modules can import shared types without
depending on each other's implementation.

## Solution B: TYPE_CHECKING

Use typing.TYPE_CHECKING and string annotations to make cross-module
type references available to static type checkers without runtime imports.

## Concepts Used

- Circular imports
- Python import system
- Module initialization
- Shared types
- typing.TYPE_CHECKING
- Forward references
- String annotations
- Dependency direction

## Project Structure

```text
t05-p05-fixing-circular-import-banking-package/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
├── src/
│   └── bank/
│       ├── __init__.py
│       ├── types.py
│       ├── accounts.py
│       └── transactions.py
└── examples/
    ├── broken/
    │   └── bank/
    │       ├── __init__.py
    │       ├── accounts.py
    │       └── transactions.py
    └── type_checking/
        └── bank/
            ├── __init__.py
            ├── accounts.py
            └── transactions.pya