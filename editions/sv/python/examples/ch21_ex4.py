def storst(a, b, c):
    if a >= b and a >= c:
        return a
    if b >= c:
        return b
    return c

print(storst(14, 31, 9))
