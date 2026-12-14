
"""Manage a hospital outpatient department queue."""

from typing import TypeAlias

Operation: TypeAlias = tuple[str, ...]


def process_queue(
    operations: list[Operation],
) -> tuple[list[str], list[str]]:
    """Process patient registration, emergency, cancellation, and serving."""

    waiting: list[str] = []
    served: list[str] = []

    for operation in operations:
        action = operation[0]

        if action == "register":
            waiting.append(operation[1])

        elif action == "emergency":
            waiting.insert(0, operation[1])

        elif action == "cancel":
            patient = operation[1]
            if patient in waiting:
                waiting.remove(patient)

        elif action == "next":
            if waiting:
                served.append(waiting.pop(0))

    return served, waiting


def main() -> None:
    """Run the OPD queue manager example."""

    operations: list[Operation] = [
        ("register", "Ravi"),
        ("register", "Meena"),
        ("emergency", "Kiran"),
        ("next",),
        ("cancel", "Meena"),
        ("next",),
    ]

    served, waiting = process_queue(operations)

    print("served =", served)
    print("waiting =", waiting)


if __name__ == "__main__":
    main()
