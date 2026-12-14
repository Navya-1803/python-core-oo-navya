# T05-P03: E-Commerce Toolkit Package Layout

## Problem Statement

Split a large e-commerce library into a structured package containing pricing
and inventory sub-packages.

Expose calculate_total from the top-level ecom package.

## Concepts Used

- Python packages
- Sub-packages
- __init__.py
- Relative and absolute imports
- Public API design
- Package organization

## Project Structure

```text
t05-p03-ecommerce-toolkit-package-layout/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── ecom/
        ├── __init__.py
        ├── checkout.py
        ├── pricing/
        │   ├── __init__.py
        │   ├── tax.py
        │   └── discount.py
        └── inventory/
            ├── __init__.py
            └── stock.py