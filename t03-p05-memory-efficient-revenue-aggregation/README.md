# T03-P05: Memory-Efficient Revenue Aggregation

## Problem Statement

Generate 1,000,000 orders where each order amount is calculated using `i % 2000`.

Calculate the total revenue for amounts greater than 1000 using:
1. List comprehension
2. Generator expression

Measure and compare peak memory usage using `tracemalloc`.

## Concepts Used

- List comprehension
- Generator expression
- Lazy evaluation
- sum()
- tracemalloc
- Memory profiling

## Project Structure

```text
t03-p05-memory-efficient-revenue-aggregation/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── revenue_aggregation/
        ├── __init__.py
        └── aggregation.py