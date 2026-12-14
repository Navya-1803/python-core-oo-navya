"""Bank accounts using TYPE_CHECKING to avoid circular imports."""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from bank.transactions import Transaction


class Account:
    """Represent a bank account."""

    def __init__(self, name: str, balance: float) -> None:
        self.name = name
        self.balance = balance
        self.transactions: list["Transaction"] = []

    def add_transaction(self, transaction: "Transaction") -> None:
        """Add a transaction to the account."""

        self.transactions.append(transaction)