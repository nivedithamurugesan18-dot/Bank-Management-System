"""
SecureBank Console Application
Week 1 - Python Backend Development
"""

from services.bank_service import BankService
from utils.menu import display_menu
from exceptions.custom_exceptions import (
    AccountNotFoundError,
    InsufficientFundsError,
    InvalidAmountError,
)


def get_integer_input(message: str) -> int:
    """
    Get a valid integer from the user.
    """

    while True:
        try:
            return int(input(message))
        except ValueError:
            print("❌ Please enter a valid number.")


def get_amount_input(message: str) -> float:
    """
    Get a valid positive amount from the user.
    """

    while True:
        try:
            return float(input(message))
        except ValueError:
            print("❌ Please enter a valid amount.")


def create_account(bank: BankService) -> None:
    """
    Handle account creation.
    """

    print("\n--- Create Account ---")

    customer_name = input("Enter customer name: ")

    try:
        account = bank.create_account(customer_name)

        print("\n✅ Account created successfully!")
        print(f"Account ID   : {account.account_id}")
        print(f"Customer Name: {account.customer_name}")
        print(f"Balance      : ₹{account.balance:.2f}")

    except ValueError as error:
        print(f"❌ {error}")


def deposit_money(bank: BankService) -> None:
    """
    Handle money deposit.
    """

    print("\n--- Deposit Money ---")

    account_id = get_integer_input("Enter account ID: ")
    amount = get_amount_input("Enter deposit amount: ₹")

    try:
        new_balance = bank.deposit(account_id, amount)

        print("\n✅ Deposit successful!")
        print(f"New Balance: ₹{new_balance:.2f}")

    except AccountNotFoundError as error:
        print(f"❌ {error}")

    except InvalidAmountError as error:
        print(f"❌ {error}")


def withdraw_money(bank: BankService) -> None:
    """
    Handle money withdrawal.
    """

    print("\n--- Withdraw Money ---")

    account_id = get_integer_input("Enter account ID: ")
    amount = get_amount_input("Enter withdrawal amount: ₹")

    try:
        new_balance = bank.withdraw(account_id, amount)

        print("\n✅ Withdrawal successful!")
        print(f"New Balance: ₹{new_balance:.2f}")

    except AccountNotFoundError as error:
        print(f"❌ {error}")

    except InvalidAmountError as error:
        print(f"❌ {error}")

    except InsufficientFundsError as error:
        print(f"❌ {error}")


def check_balance(bank: BankService) -> None:
    """
    Handle balance inquiry.
    """

    print("\n--- Check Balance ---")

    account_id = get_integer_input("Enter account ID: ")

    try:
        balance = bank.check_balance(account_id)

        print("\n✅ Account found!")
        print(f"Current Balance: ₹{balance:.2f}")

    except AccountNotFoundError as error:
        print(f"❌ {error}")


def close_account(bank: BankService) -> None:
    """
    Handle account closure.
    """

    print("\n--- Close Account ---")

    account_id = get_integer_input("Enter account ID: ")

    try:
        account = bank.close_account(account_id)

        print("\n✅ Account closed successfully!")
        print(f"Account ID   : {account.account_id}")
        print(f"Customer Name: {account.customer_name}")

    except AccountNotFoundError as error:
        print(f"❌ {error}")


def main() -> None:
    """
    Main function that runs the SecureBank application.
    """

    bank = BankService()

    print("\n🏦 Welcome to SecureBank!")
    print("Python Backend Development - Week 1")

    while True:

        display_menu()

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            create_account(bank)

        elif choice == "2":
            deposit_money(bank)

        elif choice == "3":
            withdraw_money(bank)

        elif choice == "4":
            check_balance(bank)

        elif choice == "5":
            close_account(bank)

        elif choice == "6":
            print("\nThank you for using SecureBank!")
            print("Have a great day! 👋")
            break

        else:
            print("\n❌ Invalid choice. Please select 1-6.")


if __name__ == "__main__":
    main()