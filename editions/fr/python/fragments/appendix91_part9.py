def compte_a_rebours(n):
    while n > 0:
        yield n        # en donne un, puis attend
        n -= 1

def lancement():
    yield from compte_a_rebours(3)
    yield 0

print(list(lancement()))  # [3, 2, 1, 0]
