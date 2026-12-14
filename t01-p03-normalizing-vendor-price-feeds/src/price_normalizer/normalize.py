"""Normalize vendor prices into Decimal values."""

from decimal import Decimal, ROUND_HALF_UP


def normalize_price(value: int | float | str | None) -> Decimal | None:
    """Normalize a price into a Decimal with two decimal places."""

    if value is None:
        return None

    if isinstance(value, bool):
        raise TypeError("Boolean values are not valid prices.")

    if not isinstance(value, (int, float, str)):
        raise TypeError(f"Unsupported price type: {type(value).__name__}")

    if isinstance(value, str):
        value = value.strip().replace(",", "")

    decimal_price = Decimal(str(value))

    return decimal_price.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )


def main() -> None:
    """Demonstrate price normalization."""

    vendor_prices: list[int | float | str | None] = [
        499,
        499.5,
        "1,299.00",
        " 79 ",
        None,
    ]

    normalized_prices = [
        normalize_price(price) for price in vendor_prices
    ]

    print("Original prices:", vendor_prices)
    print("Normalized prices:", normalized_prices)


if __name__ == "__main__":
    main()