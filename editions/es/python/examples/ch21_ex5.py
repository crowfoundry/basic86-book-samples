def mayor(a, b):
    if a >= b:
        return a
    return b

def maximo(a, b, c):
    return mayor(mayor(a, b), c)

print(maximo(14, 31, 9))
