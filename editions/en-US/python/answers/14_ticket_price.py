# Museum tickets, checked from the youngest up:
# the first true road is the one taken.
age = int(input())

if age < 7:
    kind = "free"
    price = 0
elif age < 16:
    kind = "child"
    price = 150
elif age < 65:
    kind = "adult"
    price = 300
else:
    kind = "senior"
    price = 150

print(f"Age {age}: {kind}, {price} c")
