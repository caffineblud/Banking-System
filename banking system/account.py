from datetime import datetime


class Account:
    account_count = 1000

    def __init__(self, holder_name, pin):
        Account.account_count += 1

        self.account_number = Account.account_count
        self.holder_name = holder_name
        self.__pin = pin
        self.__balance = 0
        self.transactions = []

    def verify_pin(self, pin):
        return self.__pin == pin

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount")
            return

        self.__balance += amount
        self.add_transaction(f"Deposited ₹{amount}")

        print(f"₹{amount} deposited successfully")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
            return

        if amount > self.__balance:
            print("Insufficient balance")
            return

        self.__balance -= amount
        self.add_transaction(f"Withdrawn ₹{amount}")

        print(f"₹{amount} withdrawn successfully")

    def check_balance(self):
        return self.__balance

    def add_transaction(self, message):
        time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.transactions.append(f"[{time}] {message}")

    def show_transactions(self):
        if not self.transactions:
            print("No transactions found")
            return

        print("\nTransaction History:")
        for transaction in self.transactions:
            print(transaction)