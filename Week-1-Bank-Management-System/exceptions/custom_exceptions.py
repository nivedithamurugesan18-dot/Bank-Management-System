"""
Custom exceptions for SecureBank Console Application
"""


class AccountNotFoundError(Exception):
    """Raised when the account ID does not exist."""
    pass


class InsufficientFundsError(Exception):
    """Raised when withdrawal amount is greater than balance."""
    pass


class InvalidAmountError(Exception):
    """Raised when amount is zero or negative."""
    pass