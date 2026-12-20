def maggiore(a, b):
    if a >= b:
        return a
    return b

def massimo(a, b, c):
    return maggiore(maggiore(a, b), c)

print(massimo(14, 31, 9))
