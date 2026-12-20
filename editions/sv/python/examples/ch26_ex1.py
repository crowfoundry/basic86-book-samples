punkt = (80, 50)
x, y = punkt
print("x är", x, "och y är", y)
print(divmod(17, 5))

def kallast_och_varmast(temperaturer):
    return min(temperaturer), max(temperaturer)

lag, hog = kallast_och_varmast([5, 3, 8, 11])
print(lag, hog)
