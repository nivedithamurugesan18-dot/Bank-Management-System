from models.account import Account


def menu():
    while True:
        print("\n========== BANK MANAGEMENT SYSTEM ==========")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Balance Check")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Create Account feature will be added in Commit 2.")

        elif choice == "2":
            print("Deposit feature will be added in Commit 2.")

        elif choice == "3":
            print("Withdraw feature will be added in Commit 3.")

        elif choice == "4":
            print("Balance Check feature will be added in Commit 3.")

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    menu()