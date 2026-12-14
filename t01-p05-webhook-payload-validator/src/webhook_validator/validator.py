"""Validate webhook payloads using type hints."""

from typing import Literal, NotRequired, TypedDict, get_args, get_origin, get_type_hints


class PaymentEvent(TypedDict):
    """Schema for a payment webhook event."""

    event_id: str
    amount: int
    currency: Literal["INR", "USD"]
    metadata: NotRequired[dict[str, str]]


def validate(payload: dict, schema: type) -> list[str]:
    """Validate a payload against a TypedDict schema."""

    errors: list[str] = []
    type_hints = get_type_hints(schema)

    required_keys = schema.__required_keys__

    for key in required_keys:
        if key not in payload:
            errors.append(f"{key}: missing required field")

    for field, expected_type in type_hints.items():
        if field not in payload:
            continue

        value = payload[field]
        origin = get_origin(expected_type)
        arguments = get_args(expected_type)

        if origin is Literal:
            if value not in arguments:
                allowed_values = ", ".join(str(item) for item in arguments)
                errors.append(
                    f"{field}: expected one of {allowed_values}, got {value}"
                )

        elif origin is dict:
            if not isinstance(value, dict):
                errors.append(
                    f"{field}: expected dict, got {type(value).__name__}"
                )
            else:
                key_type, value_type = arguments

                for dictionary_key, dictionary_value in value.items():
                    if not isinstance(dictionary_key, key_type):
                        errors.append(
                            f"{field}: dictionary key must be "
                            f"{key_type.__name__}"
                        )

                    if not isinstance(dictionary_value, value_type):
                        errors.append(
                            f"{field}: dictionary value must be "
                            f"{value_type.__name__}"
                        )

        elif not isinstance(value, expected_type):
            errors.append(
                f"{field}: expected {expected_type.__name__}, "
                f"got {type(value).__name__}"
            )

    return errors


def main() -> None:
    """Demonstrate webhook payload validation."""

    payload: dict = {
        "event_id": 123,
        "amount": "500",
        "currency": "EUR",
    }

    errors = validate(payload, PaymentEvent)

    print("Validation errors:")
    for error in errors:
        print(error)


if __name__ == "__main__":
    main()