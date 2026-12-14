"""Stripe payment provider."""


def charge(amount: float) -> str:
    """Process a payment using Stripe."""

    return f"Charged {amount:g} via stripe"