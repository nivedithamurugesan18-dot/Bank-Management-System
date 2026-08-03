class Account:
    """
    Represents a bank account.
    """

    def __init__(self, account_id, account_holder, balance=0.0):
        self.account_id = account_id
        self.account_holder = account_holder
        self.balance = balance

    def __str__(self):
        return (
            f"Account ID : {self.account_id}\n"
            f"Holder     : {self.account_holder}\n"
            f"Balance    : ₹{self.balance:.2f}"
        )