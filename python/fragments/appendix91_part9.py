def countdown(n):
    while n > 0:
        yield n        # hand over one, then wait
        n -= 1

def launch():
    yield from countdown(3)
    yield 0

print(list(launch()))  # [3, 2, 1, 0]
