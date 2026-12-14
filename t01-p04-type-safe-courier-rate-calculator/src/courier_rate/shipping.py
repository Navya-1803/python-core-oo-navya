"""Calculate courier shipping costs using type-safe service options."""

from decimal import Decimal
from typing import Literal


def ship_cost(
    service: Literal["standard", "express"],
    weight_kg: float,
    zone: Literal["local", "national"],
    insured: bool = False,
) -> Decimal:
    """Calculate shipping cost."""

    if service == "standard":
        base_cost = Decimal("40")
        cost_per_kg = Decimal("12")
    else:
        base_cost = Decimal("90")
        cost_per_kg = Decimal("20")

    weight = Decimal(str(weight_kg))

    cost = base_cost + (weight * cost_per_kg)

    if zone == "national":
        cost *= Decimal("1.5")

    if insured:
        cost *= Decimal("1.02")

    return cost.quantize(Decimal("0.01"))


def main() -> None:
    """Demonstrate courier cost calculation."""

    shipping_cost = ship_cost(
        service="express",
        weight_kg=2.5,
        zone="national",
        insured=True,
    )

    print(f"Shipping cost: ₹{shipping_cost}")


if __name__ == "__main__":
    main()