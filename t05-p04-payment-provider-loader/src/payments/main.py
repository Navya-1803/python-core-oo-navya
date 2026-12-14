"""Run payment provider examples."""

from payments.exceptions import ProviderNotFoundError
from payments.loader import get_provider


def main() -> None:
    """Load and execute payment providers using configuration."""

    config = {"provider": "razorpay"}

    provider = get_provider(config["provider"])
    print(provider.charge(500))

    try:
        get_provider("paypal")
    except ProviderNotFoundError as error:
        print(f"ProviderNotFoundError: {error}")


if __name__ == "__main__":
    main()