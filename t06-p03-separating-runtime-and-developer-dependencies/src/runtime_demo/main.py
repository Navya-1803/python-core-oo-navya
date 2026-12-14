"""Application using runtime dependencies."""

import requests


def main() -> None:
    """Display the requests package version."""

    print("Runtime environment is ready.")
    print("Requests version:", requests.__version__)


if __name__ == "__main__":
    main()