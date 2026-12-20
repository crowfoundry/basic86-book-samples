def nedrakning(n):
    while n > 0:
        yield n        # lämna över, vänta
        n -= 1

def uppskjutning():
    yield from nedrakning(3)
    yield 0

print(list(uppskjutning()))  # [3, 2, 1, 0]
