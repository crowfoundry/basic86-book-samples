# TASK: Swap places
# POINTS: 5
# BOOK: 7
# GOAL: Pia and Edgar swap seats. Swap the two names in one line, then rotate
# three seats one place to the left.
# EXPECT:
# Before: Pia | Edgar
# After: Edgar | Pia
# Seats: Lina, Benny, Option
# Rotated: Benny, Option, Lina
# END
# Swapping seats
left = "Pia"
right = "Edgar"
print("Before:", left, "|", right)
# TODO: swap left and right in one line.
print("After:", left, "|", right)

first = "Lina"
second = "Benny"
third = "Option"
print("Seats:", first + ",", second + ",", third)
# TODO: rotate the three seats one place left.
print("Rotated:", first + ",", second + ",", third)
