from savings_account import SavingsAccount
from current_account import CurrentAccount


class Bank:

    def __init__(self):
        self.accounts = []

    def create_account(self):

        print("\n1. Savings Account")
        print("2. Current Account")

        choice = input("Choose account type: ")

        name = input("Enter holder name: ")
        pin = input("Set 4-digit PIN: ")

        if choice == "1":
            account = SavingsAccount(name, pin)

        elif choice == "2":
            account = CurrentAccount(name, pin)

        else:
            print("Invalid choice")
            return

        self.accounts.append(account)

        print("\nAccount created successfully")
        print(f"Account Number: {account.account_number}")

    def find_account(self, account_number):

        for account in self.accounts:

            if str(account.account_number) == str(account_number):
                return account

        return None

    def login(self):

        account_number = input("Enter account number: ")
        pin = input("Enter PIN: ")

        account = self.find_account(account_number)

        if account and account.verify_pin(pin):
            print(f"\nWelcome {account.holder_name}")
            self.account_menu(account)

        else:
            print("Invalid account number or PIN")

    def account_menu(self, account):

        while True:

            print("\n===== ACCOUNT MENU =====")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Transaction History")

            if hasattr(account, "calculate_interest"):
                print("5. Calculate Interest")

            print("0. Logout")

            choice = input("Enter choice: ")

            if choice == "1":

                amount = float(input("Enter amount: "))
                account.deposit(amount)

            elif choice == "2":

                amount = float(input("Enter amount: "))
                account.withdraw(amount)

            elif choice == "3":

                print(f"Balance: ₹{account.check_balance()}")

            elif choice == "4":

                account.show_transactions()

            elif choice == "5" and hasattr(account, "calculate_interest"):

                account.calculate_interest()

            elif choice == "0":

                print("Logged out successfully")
                break

            else:
                print("Invalid choice")