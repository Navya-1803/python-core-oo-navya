
"""Consolidate stock quantities across multiple warehouses."""

def consolidate_stock(
    wh_a: dict[str, int],
    wh_b: dict[str, int],
    reorder_level: int,
) -> tuple[dict[str, int], list[str]]:
    """Merge warehouse stock and identify low-stock SKUs."""

    merged = wh_a.copy()

    for sku, quantity in wh_b.items():
        merged[sku] = merged.get(sku, 0) + quantity

    low_stock = sorted(
        sku for sku, quantity in merged.items()
        if quantity <= reorder_level
    )

    return merged, low_stock


def main() -> None:
    """Run the multi-warehouse stock consolidation example."""

    wh_a = {
        "SKU1": 10,
        "SKU2": 0,
        "SKU3": 5,
    }

    wh_b = {
        "SKU1": 4,
        "SKU3": 2,
        "SKU4": 9,
    }

    reorder_level = 7

    merged, low_stock = consolidate_stock(
        wh_a,
        wh_b,
        reorder_level,
    )

    print("merged =", merged)
    print("low_stock =", low_stock)


if __name__ == "__main__":
    main()
