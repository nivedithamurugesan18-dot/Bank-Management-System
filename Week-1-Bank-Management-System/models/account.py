"""
Account model for SecureBank Console Application
"""

from dataclasses import dataclass


@dataclass
class Account:
    """
    Represents a bank account.
    """

    account_id: int
    customer_name: str
    balance: float = 0.0