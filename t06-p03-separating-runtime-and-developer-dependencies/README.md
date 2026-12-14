# Separating Runtime and Developer Dependencies

## Objective

Separate production dependencies from development dependencies using
optional dependency groups in pyproject.toml.

## Runtime Dependencies

- requests

## Development Dependencies

- ruff
- mypy

## Project Structure

```text
t06-p03-separating-runtime-and-developer-dependencies/
│
├── pyproject.toml
├── README.md
└── src/
    └── runtime_demo/
        ├── __init__.py
        └── main.py