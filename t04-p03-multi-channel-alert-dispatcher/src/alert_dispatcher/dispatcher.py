"""Dispatch alerts to multiple recipients."""

from typing import Any


def notify(
    channel: str,
    message: str,
    *recipients: str,
    priority: str = "normal",
    **metadata: Any,
) -> list[dict[str, Any]]:
    """Create one alert dispatch record for every recipient."""

    return [
        {
            "channel": channel,
            "to": recipient,
            "msg": message,
            "priority": priority,
            **metadata.copy(),
        }
        for recipient in recipients
    ]


def main() -> None:
    """Run the multi-channel alert dispatcher example."""

    dispatch_records = notify(
        "sms",
        "Server down",
        "ops1",
        "ops2",
        priority="high",
        region="south",
    )

    print(dispatch_records)


if __name__ == "__main__":
    main()