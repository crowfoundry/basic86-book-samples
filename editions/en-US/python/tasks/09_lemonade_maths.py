# TASK: Lemonade maths
# POINTS: 10
# BOOK: 10
# GOAL: Kris has 4 jugs of 64 fl oz. A cup takes 10 fl oz and costs 85 c.
# Print the lemonade, the whole cups, what is left, the takings, and the
# takings as big coins of 100 c and cents.
# EXPECT:
# Lemonade: 256 fl oz
# Cups: 25
# Left in the jug: 6 fl oz
# Takings: 2125 c
# That is 21 big coins and 25 c
# END
# Kris's lemonade stand
jugs = 4
jug_oz = 64   # fluid ounces in one jug
cup_oz = 10
price = 85  # cents for one cup

lemonade = jugs * jug_oz
print("Lemonade:", lemonade, "fl oz")
# TODO: whole cups, what is left, the takings,
# and the takings as big coins and cents.
