# T01-P03: Normalizing Vendor Price Feeds

## Topic

Python Syntax, Dynamic Typing and Type Hints

## Problem Statement

Normalize vendor prices received in different formats into Decimal
values with exactly two decimal places.

## Accepted Input Types

- int
- float
- str
- None

## Rules

- Remove spaces from strings.
- Remove commas from strings.
- Convert valid prices into Decimal.
- Format/quantize prices to two decimal places.
- Return None for None.
- Raise TypeError for unsupported types.

## Sample Input

[499, 499.5, "1,299.00", " 79 ", None]

## Sample Output

[
    Decimal("499.00"),
    Decimal("499.50"),
    Decimal("1299.00"),
    Decimal("79.00"),
    None
]

## Approach

1. Return None if the value is None.
2. Reject unsupported data types.
3. Clean string values by removing whitespace and commas.
4. Convert the value to Decimal.
5. Quantize the result to two decimal places.

## Complexity

Time Complexity: O(n) for string cleanup, where n is the string length.

Space Complexity: O(n) for the cleaned string.

## Setup

uv pip install -r requirements-dev.txt

uv pip install -e .

## Run

uv run --active python -m price_normalizer.normalize

## Code Quality

uv run --active ruff check .

uv run --active black --check .

uv run --active mypy src