# TASK: Price tags
# POINTS: 10
# BOOK: 11
# GOAL: Print the fair's price list with names on the left and prices on the
# right with two decimals. Keep prices in cents and divide by 100 only
# when printing.
# EXPECT:
# Lemonade          0.85
# Biscuit           0.30
# Knitted scarf    12.00
# ----------------------
# Total            13.15
# END
# The fair's price list, in cents
lemonade = 85
biscuit = 30
scarf = 1200
total = lemonade + biscuit + scarf

print(f"{'Lemonade':<16}{lemonade / 100}")
# TODO: put every price on the right with two
# decimals, add the other lines and the total.
