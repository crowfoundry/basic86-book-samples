def le_plus_grand(a, b, c):
    if a >= b and a >= c:
        return a
    if b >= c:
        return b
    return c

print(le_plus_grand(14, 31, 9))
