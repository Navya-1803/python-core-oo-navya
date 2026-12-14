# T01-P04: Type-Safe Courier Rate Calculator

## Topic

Python Syntax, Dynamic Typing and Type Hints

## Problem Statement

Calculate courier shipping costs based on service type, package weight,
delivery zone, and insurance.

## Service Types

- standard
- express

## Zones

- local
- national

## Pricing

Standard:
- Base: 40
- Per kg: 12

Express:
- Base: 90
- Per kg: 20

National delivery:
- Multiply the cost by 1.5

Insurance:
- Adds 2% to the calculated cost

## Sample Input

ship_cost("express", 2.5, "national", insured=True)

## Sample Output

Decimal("214.20")

## Approach

1. Select the base cost and per-kilogram rate.
2. Convert weight into Decimal.
3. Calculate base cost plus weight charge.
4. Apply the national-zone multiplier when applicable.
5. Apply insurance when enabled.
6. Return the final cost as Decimal.

## Setup

uv pip install -r requirements-dev.txt

uv pip install -e .

## Run

uv run --active python -m courier_rate.shipping

## Code Quality

uv run --active ruff check .

uv run --active black --check .

uv run --active mypy src