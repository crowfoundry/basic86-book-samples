# TASK: Pocket money account
# POINTS: 10
# BOOK: 31
# GOAL: Write a class Account with an owner and a balance in cents,
# deposit(cents), spend(cents) that refuses when there is not enough,
# and __str__. Run the week from the starter.
# EXPECT:
# Edgar: 500 c
# Edgar: 380 c
# Not enough for 400 c
# Edgar: 380 c
# Edgar: 630 c
# END
# Edgar's pocket money account
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    # TODO: deposit, spend (it refuses when there
    # is not enough), and __str__.


account = Account("Edgar", 500)
print(account)
account.spend(120)
print(account)
account.spend(400)
print(account)
account.deposit(250)
print(account)
