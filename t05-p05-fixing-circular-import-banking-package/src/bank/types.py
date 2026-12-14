"""Shared banking data types."""

from dataclasses import dataclass


@dataclass
class Transaction:
    """Represent a bank transaction."""

    amount: float
    transaction_type: str