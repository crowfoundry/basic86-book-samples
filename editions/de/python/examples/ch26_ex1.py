punkt = (80, 50)
x, y = punkt
print("x ist", x, "und y ist", y)
print(divmod(17, 5))

def kaeltester_und_waermster(temperaturen):
    return min(temperaturen), max(temperaturen)

tief, hoch = kaeltester_und_waermster(
    [5, 3, 8, 11])
print(tief, hoch)
