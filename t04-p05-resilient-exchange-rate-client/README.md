# T04-P05: Resilient Exchange-Rate Client

## Problem Statement

A fintech application calls an exchange-rate API that may temporarily fail.

Implement two decorators:

- retry(times=3): retries failed function calls.
- ttl_cache(seconds=60): caches successful results for 60 seconds.

Use closures, functools.wraps, and injectable clock and sleep functions.

## Concepts Used

- Decorators
- Decorator factories
- Closures
- Nested functions
- functools.wraps
- Callable
- ParamSpec and TypeVar
- Retry mechanism
- TTL caching
- Dependency injection

## Project Structure

```text
t04-p05-resilient-exchange-rate-client/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── exchange_client/
        ├── __init__.py
        ├── decorators.py
        └── client.py