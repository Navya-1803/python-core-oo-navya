"""Razorpay payment provider."""


def charge(amount: float) -> str:
    """Process a payment using Razorpay."""

    return f"Charged {amount:g} via razorpay"