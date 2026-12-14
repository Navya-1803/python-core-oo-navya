"""Convert distance and weight units."""

import sys

KM_TO_MILES_FACTOR = 0.621371
KG_TO_LB_FACTOR = 2.20462


def km_to_miles(kilometres: float) -> float:
    """Convert kilometres to miles."""

    return round(kilometres * KM_TO_MILES_FACTOR, 2)


def kg_to_lb(kilograms: float) -> float:
    """Convert kilograms to pounds."""

    return round(kilograms * KG_TO_LB_FACTOR, 2)


def main() -> None:
    """Run the unit conversion command-line interface."""

    if len(sys.argv) != 3:
        print("Usage: python -m logistics.units <value> <km|kg>")
        return

    try:
        value = float(sys.argv[1])
    except ValueError:
        print("Error: value must be numeric.")
        return

    unit = sys.argv[2].lower()

    if unit == "km":
        print(f"{km_to_miles(value):.2f} miles")
    elif unit == "kg":
        print(f"{kg_to_lb(value):.2f} pounds")
    else:
        print("Error: supported units are km and kg.")


if __name__ == "__main__":
    main()