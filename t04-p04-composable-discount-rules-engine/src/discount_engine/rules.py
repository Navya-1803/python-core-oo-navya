"""Composable discount rules using first-class functions and closures."""

from collections.abc import Callable

DiscountRule = Callable[[float], float]


def percent_off(pct: float) -> DiscountRule:
    """Return a rule that reduces the price by a percentage."""

    def apply(price: float) -> float:
        return price * (1 - pct / 100)

    return apply


def flat_off(amount: float) -> DiscountRule:
    """Return a rule that subtracts a fixed amount from the price."""

    def apply(price: float) -> float:
        return price - amount

    return apply


def min_price(floor: float) -> DiscountRule:
    """Return a rule that enforces a minimum price."""

    def apply(price: float) -> float:
        return max(price, floor)

    return apply


def apply_discounts(price: float, rules: list[DiscountRule]) -> float:
    """Apply discount rules sequentially and return the final price."""

    for rule in rules:
        price = rule(price)

    return round(price, 2)


def main() -> None:
    """Run the composable discount rules examples."""

    rules = [
        percent_off(10),
        flat_off(100),
        min_price(500),
    ]

    print(apply_discounts(2000.0, rules))
    print(apply_discounts(550.0, rules))


if __name__ == "__main__":
    main()