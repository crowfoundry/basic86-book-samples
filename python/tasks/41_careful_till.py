# TASK: The careful till
# POINTS: 15
# BOOK: 33
# GOAL: Read six price lines. Turn each into an int inside try; negative
# prices raise your own ValueError("a price cannot be negative"). Report
# bad lines with the reason, add up the good ones, and print the
# dearest.
# INPUT:
# 85
# 8O
# 120
# 
# -30
# 45
# END
# EXPECT:
# Line 2: '8O' is not a price (invalid literal for int() with base 10: '8O')
# Line 4: '' is not a price (invalid literal for int() with base 10: '')
# Line 5: '-30' is not a price (a price cannot be negative)
# 3 prices, total 250 c
# Dearest: 120 c
# END
# The careful till
prices = []
for number in range(1, 7):
    line = input()
    # TODO: catch the ValueError, refuse negative
    # prices, and report bad lines.
    prices.append(int(line))

print(f"{len(prices)} prices, total {sum(prices)} c")
print(f"Dearest: {max(prices)} c")
