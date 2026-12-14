"""Transactions using TYPE_CHECKING to avoid circular imports."""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from bank.accounts import Account


class Transaction:
    """Represent a bank transaction."""

    def __init__(self, account: "Account", amount: float) -> None:
        self.account = account
        self.amount = amount

    def apply(self) -> None:
        """Apply the transaction amount to the account balance."""

        self.account.balance += self.amount