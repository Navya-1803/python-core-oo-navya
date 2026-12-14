# T05-P04: Payment Provider Loader

## Problem Statement

Build a configuration-driven payment provider loader that dynamically imports
Razorpay or Stripe without importing every provider at application startup.

Unknown providers must raise ProviderNotFoundError listing available providers.

## Concepts Used

- Dynamic imports
- importlib.import_module()
- Python packages
- Module objects
- Custom exceptions
- Configuration-driven design

## Project Structure

```text
t05-p04-payment-provider-loader/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── payments/
        ├── __init__.py
        ├── exceptions.py
        ├── loader.py
        ├── main.py
        └── providers/
            ├── __init__.py
            ├── razorpay.py
            └── stripe.py