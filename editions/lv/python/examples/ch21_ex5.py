def lielaks(a, b):
    if a >= b:
        return a
    return b

def lielakais(a, b, c):
    return lielaks(lielaks(a, b), c)

print(lielakais(14, 31, 9))
