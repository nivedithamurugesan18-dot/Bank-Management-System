from services.bank_service import accounts


def display_menu():
    print("\n========== BANK MANAGEMENT SYSTEM ==========")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Balance Check")
    print("5. Exit")


def main():

    while True:

        display_menu()

        choice = input("Enter your choice : ")

        if choice == "1":
            print("\nCreate Account feature will be implemented in Commit 2.")

        elif choice == "2":
            print("\nDeposit feature will be implemented in Commit 2.")

        elif choice == "3":
            print("\nWithdraw feature will be implemented in Commit 3.")

        elif choice == "4":
            print("\nBalance Check feature will be implemented in Commit 3.")

        elif choice == "5":
            print("\nThank You!")
            break

        else:
            print("\nInvalid Choice.")


if __name__ == "__main__":
    main()