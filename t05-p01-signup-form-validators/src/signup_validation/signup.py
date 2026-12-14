"""Signup validation using reusable validator functions."""

from typing import TypedDict

from signup_validation.validators import is_strong_password, is_valid_email


class SignupResult(TypedDict):
    """Represent the result of signup validation."""

    ok: bool
    errors: list[str]


def signup(email: str, password: str) -> SignupResult:
    """Validate signup details and return the combined result."""

    errors: list[str] = []

    if not is_valid_email(email):
        errors.append("invalid_email")

    if not is_strong_password(password):
        errors.append("weak_password")

    return {
        "ok": len(errors) == 0,
        "errors": errors,
    }


def main() -> None:
    """Run signup validation examples."""

    print(signup("asha@x.com", "Passw0rd!"))
    print(signup("asha", "abc"))


if __name__ == "__main__":
    main()