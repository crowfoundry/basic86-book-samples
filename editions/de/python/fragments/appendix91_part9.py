def countdown(n):
    while n > 0:
        yield n        # liefern, dann warten
        n -= 1

def start():
    yield from countdown(3)
    yield 0

print(list(start()))  # [3, 2, 1, 0]
