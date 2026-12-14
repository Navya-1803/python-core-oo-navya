# T01-P05: Webhook Payload Validator Using Type Hints

## Topic

Python Syntax, Dynamic Typing and Type Hints

## Problem Statement

Validate payment webhook payloads using a TypedDict schema and Python
type hints.

## PaymentEvent Schema

- event_id: str
- amount: int
- currency: Literal["INR", "USD"]
- metadata: optional dict[str, str]

## Sample Input

{
    "event_id": 123,
    "amount": "500",
    "currency": "EUR"
}

## Sample Output

[
    "event_id: expected str, got int",
    "amount: expected int, got str",
    "currency: expected one of INR, USD, got EUR"
]

## Approach

1. Define the payload structure using TypedDict.
2. Extract type hints using get_type_hints.
3. Identify required fields.
4. Check for missing fields.
5. Inspect each field's expected type.
6. Validate Literal values.
7. Validate dictionary fields.
8. Collect every error and return the error list.

## Setup

uv pip install -r requirements-dev.txt

uv pip install -e .

## Run

uv run --active python -m webhook_validator.validator

## Code Quality

uv run --active ruff check .

uv run --active black --check .

uv run --active mypy src