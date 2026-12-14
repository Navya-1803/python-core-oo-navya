# T04-P03: Multi-Channel Alert Dispatcher

## Problem Statement

An operations team sends the same alert to multiple on-call engineers
through different channels.

Implement notify() to generate one dispatch record per recipient,
including priority and additional metadata.

## Concepts Used

- *args
- **kwargs
- Variadic positional arguments
- Variadic keyword arguments
- Default arguments
- Dictionary unpacking
- List comprehensions
- Type hints

## Project Structure

```text
t04-p03-multi-channel-alert-dispatcher/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── alert_dispatcher/
        ├── __init__.py
        └── dispatcher.py