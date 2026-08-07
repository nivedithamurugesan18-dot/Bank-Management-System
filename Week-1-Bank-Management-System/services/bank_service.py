"""
Banking operations for SecureBank Console Application.
"""

from models.account import Account
from data.accounts import accounts
from exceptions.custom_exceptions import (
    AccountNotFoundError,
    InsufficientFundsError,
    InvalidAmountError,
)


class BankService:
    """
    Handles all banking operations.
    """

    def __init__(self):
        # Start account IDs from 1001.
        self.next_account_id = 1001

    def create_account(self, customer_name: str) -> Account:
        """
        Create a new bank account.
        """

        if not customer_name.strip():
            raise ValueError("Customer name cannot be empty.")

        account = Account(
            account_id=self.next_account_id,
            customer_name=customer_name.strip(),
            balance=0.0,
        )

        accounts[self.next_account_id] = account

        self.next_account_id += 1

        return account

    def deposit(self, account_id: int, amount: float) -> float:
        """
        Deposit money into an account.
        """

        account = self._get_account(account_id)

        self._validate_amount(amount)

        account.balance += amount

        return account.balance

    def withdraw(self, account_id: int, amount: float) -> float:
        """
        Withdraw money from an account.
        """

        account = self._get_account(account_id)

        self._validate_amount(amount)

        if amount > account.balance:
            raise InsufficientFundsError(
                f"Insufficient funds. Current balance: ₹{account.balance:.2f}"
            )

        account.balance -= amount

        return account.balance

    def check_balance(self, account_id: int) -> float:
        """
        Return the current account balance.
        """

        account = self._get_account(account_id)

        return account.balance

    def close_account(self, account_id: int) -> Account:
        """
        Close an existing account.
        """

        account = self._get_account(account_id)

        del accounts[account_id]

        return account

    def _get_account(self, account_id: int) -> Account:
        """
        Find an account by ID.
        """

        if account_id not in accounts:
            raise AccountNotFoundError(
                f"Account ID {account_id} does not exist."
            )

        return accounts[account_id]

    @staticmethod
    def _validate_amount(amount: float) -> None:
        """
        Make sure the amount is greater than zero.
        """

        if amount <= 0:
            raise InvalidAmountError(
                "Amount must be greater than zero."
            )