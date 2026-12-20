# TASK: Ticket prices
# POINTS: 10
# BOOK: 14
# GOAL: Read an age and print the museum ticket: under 7 free, 7 to 15 child
# 150 c, 16 to 64 adult 300 c, 65 and over senior 150 c. TEST uses the
# edge 16.
# INPUT:
# 16
# END
# EXPECT:
# Age 16: adult, 300 c
# END
# Museum tickets
age = int(input())

if age < 7:
    kind = "free"
    price = 0
else:
    kind = "child"
    price = 150
# TODO: add the adult and senior roads with elif.

print(f"Age {age}: {kind}, {price} c")
