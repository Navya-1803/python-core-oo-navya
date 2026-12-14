
"""Generate a list of in-stock products."""

def get_in_stock_products(products: list[dict[str, str | int]]) -> list[str]:
    """Return uppercase names of products that are in stock."""

    return [
        product["name"].upper()
        for product in products
        if isinstance(product["name"], str)
        and isinstance(product["stock"], int)
        and product["stock"] > 0
    ]


def main() -> None:
    """Run the in-stock product listing example."""

    products: list[dict[str, str | int]] = [
        {"name": "Laptop", "stock": 5},
        {"name": "Mouse", "stock": 12},
        {"name": "Webcam", "stock": 0},
    ]

    in_stock = get_in_stock_products(products)

    print("In-stock products:", in_stock)


if __name__ == "__main__":
    main()
