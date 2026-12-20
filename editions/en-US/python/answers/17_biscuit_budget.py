# Option's biscuits: a whole day needs 3.
biscuits = 20
per_day = 3
day = 0

while biscuits >= per_day:
    biscuits = biscuits - per_day
    day = day + 1
    print(f"Day {day}: {biscuits} left")

print(biscuits, "left for the weekend")
