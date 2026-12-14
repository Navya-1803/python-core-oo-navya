"""Analyze cinema seat availability and occupancy."""

def get_free_seats(grid: list[list[int]]) -> list[str]:
    """Return labels for all available seats."""

    return [
        f"{chr(65 + row_index)}{seat_index + 1}"
        for row_index, row in enumerate(grid)
        for seat_index, seat in enumerate(row)
        if seat == 0
    ]


def get_row_occupancy(grid: list[list[int]]) -> list[float]:
    """Return the booked-seat percentage for each row."""

    return [
        round(sum(row) / len(row) * 100, 1)
        for row in grid
        if row
    ]


def get_column_occupancy(grid: list[list[int]]) -> list[float]:
    """Return the booked-seat percentage for each column."""

    if not grid or not grid[0]:
        return []

    return [
        round(sum(column) / len(column) * 100, 1)
        for column in zip(*grid)
    ]


def main() -> None:
    """Run the cinema seat availability example."""

    grid = [
        [1, 0, 1],
        [0, 0, 1],
        [1, 1, 0],
    ]

    free = get_free_seats(grid)
    row_occupancy = get_row_occupancy(grid)
    column_occupancy = get_column_occupancy(grid)

    print("Free seats:", free)
    print("Row occupancy:", row_occupancy)
    print("Column occupancy:", column_occupancy)


if __name__ == "__main__":
    main()