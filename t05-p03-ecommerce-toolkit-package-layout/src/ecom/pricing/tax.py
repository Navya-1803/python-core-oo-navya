"""Tax calculation functions."""


def gst(amount: float, gst_rate: float = 0.18) -> float:
    """Calculate GST for an amount."""

    return round(amount * gst_rate, 2)