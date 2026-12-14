"""Convert currencies using exchange rates and an optional percentage adjustment."""

DEFAULT_RATES: dict[tuple[str, str], float] = {
    ("USD", "INR"): 83.0,
    ("INR", "USD"): 1 / 83.0,
}


def convert(
    amount: float,
    from_cur: str = "USD",
    to_cur: str = "INR",
    rates: dict[tuple[str, str], float] | None = None,
    *,
    fee_pct: float = 0.0,
) -> float:
    """Convert an amount between currencies and round the result to two decimals."""

    exchange_rates = DEFAULT_RATES if rates is None else rates
    currency_pair = (from_cur.upper(), to_cur.upper())

    if currency_pair not in exchange_rates:
        raise ValueError(f"Exchange rate not available: {currency_pair}")

    rate = exchange_rates[currency_pair]
    converted_amount = amount * rate

    # The workbook's sample output applies fee_pct as a deduction.
    adjusted_amount = converted_amount * (1 - fee_pct / 100)

    return round(adjusted_amount, 2)


def main() -> None:
    """Run the forex currency converter examples."""

    print(f"{convert(100):.2f}")
    print(f"{convert(100, fee_pct=1.5):.2f}")


if __name__ == "__main__":
    main()