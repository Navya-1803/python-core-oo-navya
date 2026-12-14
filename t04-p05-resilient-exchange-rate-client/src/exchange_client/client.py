"""Exchange-rate client with retry and caching."""

from exchange_client.decorators import retry, ttl_cache


def main() -> None:
    """Run the resilient exchange-rate client example."""

    current_time = [100.0]
    underlying_calls = [0]

    def fake_clock() -> float:
        return current_time[0]

    def fake_sleep(seconds: float) -> None:
        current_time[0] += seconds

    @ttl_cache(seconds=60, clock=fake_clock)
    @retry(times=3, sleep_func=fake_sleep)
    def get_rate(currency: str) -> float:
        """Retrieve an exchange rate with simulated transient failures."""

        underlying_calls[0] += 1

        if underlying_calls[0] <= 2:
            raise ConnectionError("Temporary exchange-rate API failure.")

        exchange_rates = {
            "USD": 83.2,
        }

        return exchange_rates[currency]

    first_result = get_rate("USD")
    print(first_result)

    current_time[0] += 10

    second_result = get_rate("USD")
    print("Underlying calls:", underlying_calls[0])


if __name__ == "__main__":
    main()