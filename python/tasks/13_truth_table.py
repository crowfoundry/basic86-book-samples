# TASK: Truth table
# POINTS: 10
# BOOK: 13
# GOAL: Print the truth table of and and or for all four pairs of True and
# False, in aligned columns. Use str() before padding: f"{str(a):<6}",
# because a bool padded directly prints as 1 or 0.
# EXPECT:
# a     b     and   or
# True  True  True  True
# True  False False True
# False True  False True
# False False False False
# END
# The truth table of and and or
print(f"{'a':<6}{'b':<6}{'and':<6}or")
a = True
b = True
print(f"{str(a):<6}{str(b):<6}{str(a and b):<6}{a or b}")
# TODO: the three other pairs.
