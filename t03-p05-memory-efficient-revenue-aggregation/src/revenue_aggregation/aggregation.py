"""Compare list and generator expressions for revenue aggregation."""

import tracemalloc

ORDER_COUNT = 1_000_000
MINIMUM_AMOUNT = 1000


def calculate_with_list(n: int) -> tuple[int, int]:
    """Calculate revenue using a list comprehension and measure peak memory."""

    tracemalloc.start()

    amounts = [i % 2000 for i in range(n) if i % 2000 > MINIMUM_AMOUNT]
    total = sum(amounts)

    _, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return total, peak_memory


def calculate_with_generator(n: int) -> tuple[int, int]:
    """Calculate revenue using a generator expression and measure peak memory."""

    tracemalloc.start()

    amounts = (i % 2000 for i in range(n) if i % 2000 > MINIMUM_AMOUNT)
    total = sum(amounts)

    _, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return total, peak_memory


def main() -> None:
    """Run both revenue aggregation approaches and compare memory usage."""

    list_total, list_peak = calculate_with_list(ORDER_COUNT)
    generator_total, generator_peak = calculate_with_generator(ORDER_COUNT)

    print(f"Total revenue (list): {list_total}")
    print(f"Total revenue (generator): {generator_total}")

    print(f"List comprehension peak memory: {list_peak / (1024 * 1024):.2f} MB")
    print(
        "Generator expression peak memory: "
        f"{generator_peak / (1024 * 1024):.4f} MB"
    )

    print(
        "Memory saved: "
        f"{(list_peak - generator_peak) / (1024 * 1024):.2f} MB"
    )


if __name__ == "__main__":
    main()