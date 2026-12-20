def plus_grand(a, b):
    if a >= b:
        return a
    return b

def le_plus_grand(a, b, c):
    return plus_grand(plus_grand(a, b), c)

print(le_plus_grand(14, 31, 9))
