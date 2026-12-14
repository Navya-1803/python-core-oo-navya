# T05-P02: Logistics Unit Conversion

## Problem Statement

Create a reusable unit conversion module for a logistics company.

The module must support kilometre-to-mile and kilogram-to-pound conversions.
It must work as both an importable library and a command-line tool.

## Concepts Used

- Python modules
- Module-level constants
- Import statements
- Functions
- Command-line arguments
- sys.argv
- __name__ == "__main__"
- Reusable modules

## Project Structure

```text
t05-p02-logistics-unit-conversion/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── logistics/
        ├── __init__.py
        └── units.py