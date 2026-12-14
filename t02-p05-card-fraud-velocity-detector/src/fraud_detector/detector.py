
"""Detect suspicious card transaction velocity and device hopping."""

from collections import defaultdict, deque
from collections.abc import Sequence

Transaction = tuple[str, str, str, int]
Alert = tuple[str, str]


def detect_fraud(transactions: Sequence[Transaction]) -> list[Alert]:
    """Detect the first transaction breaking each fraud rule per card."""

    velocity_windows: dict[str, deque[int]] = defaultdict(deque)
    device_windows: dict[str, deque[tuple[int, str]]] = defaultdict(deque)

    flagged_rules: set[tuple[str, str]] = set()
    alerts: list[Alert] = []

    for transaction_id, card, device, timestamp in transactions:
        velocity_window = velocity_windows[card]
        device_window = device_windows[card]

        # Maintain the 60-second transaction window.
        while (
            velocity_window
            and timestamp - velocity_window[0] > 60
        ):
            velocity_window.popleft()

        velocity_window.append(timestamp)

        # Maintain the 10-minute device window.
        while (
            device_window
            and timestamp - device_window[0][0] > 600
        ):
            device_window.popleft()

        device_window.append((timestamp, device))

        # Rule 1: More than 3 transactions within 60 seconds.
        if (
            len(velocity_window) > 3
            and (card, "VELOCITY") not in flagged_rules
        ):
            alerts.append((transaction_id, "VELOCITY"))
            flagged_rules.add((card, "VELOCITY"))

        # Rule 2: 3 or more distinct devices within 10 minutes.
        distinct_devices = {
            current_device
            for _, current_device in device_window
        }

        if (
            len(distinct_devices) >= 3
            and (card, "DEVICE_HOPPING") not in flagged_rules
        ):
            alerts.append((transaction_id, "DEVICE_HOPPING"))
            flagged_rules.add((card, "DEVICE_HOPPING"))

    return alerts


def main() -> None:
    """Run the card fraud velocity detector example."""

    transactions: list[Transaction] = [
        ("T1", "C1", "D1", 0),
        ("T2", "C1", "D1", 10),
        ("T3", "C1", "D1", 20),
        ("T4", "C1", "D1", 30),
        ("T5", "C2", "D1", 35),
        ("T6", "C2", "D2", 100),
        ("T7", "C2", "D3", 200),
    ]

    alerts = detect_fraud(transactions)

    print("alerts =", alerts)


if __name__ == "__main__":
    main()
