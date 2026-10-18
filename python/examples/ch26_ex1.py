point = (80, 50)
x, y = point
print("x is", x, "and y is", y)
print(divmod(17, 5))

def coldest_and_warmest(temps):
    return min(temps), max(temps)

low, high = coldest_and_warmest([5, 3, 8, 11])
print(low, high)
