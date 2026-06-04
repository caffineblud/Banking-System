from account import Account


class CurrentAccount(Account):

    def __init__(self, holder_name, pin):
        super().__init__(holder_name, pin)
        self.overdraft_limit = 5000

    def withdraw(self, amount):

        if amount <= self.check_balance() + self.overdraft_limit:

            balance = self.check_balance()

            self._Account__balance = balance - amount

            self.add_transaction(f"Withdrawn ₹{amount}")

            print(f"₹{amount} withdrawn successfully")

        else:
            print("Overdraft limit exceeded")