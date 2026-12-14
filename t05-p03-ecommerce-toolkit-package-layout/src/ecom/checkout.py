"""E-commerce checkout calculations."""

from ecom.pricing.discount import apply_discount
from ecom.pricing.tax import gst


def calculate_total(
    prices: list[float],
    gst_rate: float = 0.18,
    discount_rate: float = 0.0,
) -> float:
    """Calculate discounted subtotal plus GST."""

    subtotal = sum(prices)
    discounted_subtotal = apply_discount(subtotal, discount_rate)
    tax_amount = gst(discounted_subtotal, gst_rate)

    return round(discounted_subtotal + tax_amount, 2)