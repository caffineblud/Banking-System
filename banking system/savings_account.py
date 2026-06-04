from account import Account


class SavingsAccount(Account):

    def __init__(self, holder_name, pin):
        super().__init__(holder_name, pin)
        self.interest_rate = 4

    def calculate_interest(self):
        balance = self.check_balance()
        interest = balance * self.interest_rate / 100

        print(f"Interest earned: ₹{interest}")