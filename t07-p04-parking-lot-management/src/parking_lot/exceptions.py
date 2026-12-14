"""Custom exceptions for parking lot management."""


class LotFullError(Exception):
    """Raised when no parking slots are available."""


class InvalidTicketError(Exception):
    """Raised when an unknown parking ticket is used."""