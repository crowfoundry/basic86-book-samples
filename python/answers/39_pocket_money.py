# Edgar's pocket money account.
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance  # in cents

    def deposit(self, cents):
        self.balance += cents

    def spend(self, cents):
        if cents > self.balance:
            print(f"Not enough for {cents} c")
            return
        self.balance -= cents

    def __str__(self):
        return (f"{self.owner}: "
                + f"{self.balance} c")


account = Account("Edgar", 500)
print(account)
account.spend(120)
print(account)
account.spend(400)
print(account)
account.deposit(250)
print(account)
