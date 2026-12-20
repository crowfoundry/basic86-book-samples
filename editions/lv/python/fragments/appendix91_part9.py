def atskaitit(n):
    while n > 0:
        yield n        # atdod vienu, tad gaidi
        n -= 1

def starts():
    yield from atskaitit(3)
    yield 0

print(list(starts()))  # [3, 2, 1, 0]
