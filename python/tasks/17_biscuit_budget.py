# TASK: Biscuit budget
# POINTS: 10
# BOOK: 15
# GOAL: Option has 20 biscuits and eats 3 a day. Print what is left after each
# whole day while there are enough, then the weekend line.
# EXPECT:
# Day 1: 17 left
# Day 2: 14 left
# Day 3: 11 left
# Day 4: 8 left
# Day 5: 5 left
# Day 6: 2 left
# 2 left for the weekend
# END
# Option's biscuits
biscuits = 20
per_day = 3
day = 0
# TODO: repeat while there are enough biscuits.
biscuits = biscuits - per_day
day = day + 1
print(f"Day {day}: {biscuits} left")
