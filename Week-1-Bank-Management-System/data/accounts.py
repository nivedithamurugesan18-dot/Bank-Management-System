"""
In-memory account storage for SecureBank Console Application.
"""

from models.account import Account


# Dictionary to store all bank accounts.
# Key   -> Account ID
# Value -> Account object
accounts: dict[int, Account] = {}