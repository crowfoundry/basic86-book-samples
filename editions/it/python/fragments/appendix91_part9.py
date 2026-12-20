def conto_alla_rovescia(n):
    while n > 0:
        yield n     # consegna uno, poi aspetta
        n -= 1

def lancio():
    yield from conto_alla_rovescia(3)
    yield 0

print(list(lancio()))  # [3, 2, 1, 0]
