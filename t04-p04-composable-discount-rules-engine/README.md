# T04-P04: Composable Discount Rules Engine

## Problem Statement

Marketing changes discount campaigns frequently. Create reusable discount
rule factories that return functions and apply those functions in sequence.

## Concepts Used

- First-class functions
- Higher-order functions
- Closures
- Nested functions
- Callable type hints
- Function composition
- Rule pipelines

## Project Structure

```text
t04-p04-composable-discount-rules-engine/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── discount_engine/
        ├── __init__.py
        └── rules.py