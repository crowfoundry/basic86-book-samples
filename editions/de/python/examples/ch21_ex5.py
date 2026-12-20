def groesser(a, b):
    if a >= b:
        return a
    return b

def groesste(a, b, c):
    return groesser(groesser(a, b), c)

print(groesste(14, 31, 9))
