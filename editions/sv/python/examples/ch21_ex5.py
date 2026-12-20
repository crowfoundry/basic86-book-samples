def storre(a, b):
    if a >= b:
        return a
    return b

def storst(a, b, c):
    return storre(storre(a, b), c)

print(storst(14, 31, 9))
