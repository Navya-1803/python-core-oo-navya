"""Inventory stock management functions."""

from collections.abc import Mapping


def is_in_stock(
    inventory: Mapping[str, int],
    sku: str,
    quantity: int = 1,
) -> bool:
    """Check whether the requested quantity is available."""

    return inventory.get(sku, 0) >= quantity