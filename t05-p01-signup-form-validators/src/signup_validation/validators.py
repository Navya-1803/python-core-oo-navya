"""Reusable email and password validation functions."""

import re


def is_valid_email(text: str) -> bool:
    """Return whether the supplied email address has a valid basic format."""

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return re.fullmatch(pattern, text) is not None


def is_strong_password(text: str) -> bool:
    """Check password length, uppercase, digit, and symbol requirements."""

    return (
        len(text) >= 8
        and any(char.isupper() for char in text)
        and any(char.isdigit() for char in text)
        and any(not char.isalnum() for char in text)
    )