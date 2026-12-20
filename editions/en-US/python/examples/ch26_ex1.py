point = (80, 50)
x, y = point
print("x is", x, "and y is", y)
print(divmod(17, 5))

def coldest_and_warmest(temps):
    return min(temps), max(temps)

low, high = coldest_and_warmest([41, 37, 52])
print(low, high)
