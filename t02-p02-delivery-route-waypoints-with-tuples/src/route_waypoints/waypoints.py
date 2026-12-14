
"""Process delivery route waypoints using tuples."""

Coordinate = tuple[float, float]


def calculate_route(
    coordinates: list[Coordinate],
) -> tuple[Coordinate, Coordinate, tuple[float, float, float, float]]:
    """Return start, end, and bounding box for route coordinates."""

    if not coordinates:
        raise ValueError("At least one coordinate is required.")

    start = coordinates[0]
    end = coordinates[-1]

    latitudes = [coordinate[0] for coordinate in coordinates]
    longitudes = [coordinate[1] for coordinate in coordinates]

    bounding_box = (
        min(latitudes),
        max(latitudes),
        min(longitudes),
        max(longitudes),
    )

    return start, end, bounding_box


def demonstrate_immutability(coordinate: Coordinate) -> None:
    """Demonstrate that tuple elements cannot be modified."""

    try:
        coordinate[0] = 14.00  # type: ignore[index]
    except TypeError as error:
        print(f"Tuple modification error: {error}")


def main() -> None:
    """Run the delivery route waypoint example."""

    coordinates: list[Coordinate] = [
        (13.08, 80.27),
        (13.00, 80.20),
        (12.97, 80.22),
    ]

    start, end, bounding_box = calculate_route(coordinates)

    print("start =", start)
    print("end =", end)
    print("bounding_box =", bounding_box)

    demonstrate_immutability(start)


if __name__ == "__main__":
    main()
