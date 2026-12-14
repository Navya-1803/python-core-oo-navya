"""Discount calculation functions."""


def apply_discount(amount: float, discount_rate: float = 0.0) -> float:
    """Apply a percentage discount to an amount."""

    return round(amount * (1 - discount_rate), 2)