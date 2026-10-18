# The fair's price list. Prices stay in
# cents; we divide by 100 only to print.
lemonade = 85
biscuit = 30
scarf = 1200
total = lemonade + biscuit + scarf

# :<16 pads the name on the right,
# :>6.2f puts the price on the right
print(f"{'Lemonade':<16}{lemonade/100:>6.2f}")
print(f"{'Biscuit':<16}{biscuit/100:>6.2f}")
name = "Knitted scarf"
print(f"{name:<16}{scarf/100:>6.2f}")
print("-" * 22)
print(f"{'Total':<16}{total/100:>6.2f}")
