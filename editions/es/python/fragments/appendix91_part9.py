def cuenta_atras(n):
    while n > 0:
        yield n        # entrega uno y espera
        n -= 1

def lanzamiento():
    yield from cuenta_atras(3)
    yield 0

print(list(lanzamiento()))  # [3, 2, 1, 0]
