"""Application demonstrating reproducible dependencies."""

import requests


def main() -> None:
    """Display the installed requests version."""

    print("Requests version:", requests.__version__)
    print("Application environment is ready.")


if __name__ == "__main__":
    main()