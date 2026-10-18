def countdown(n):
    print("(starting)")
    while n > 0:
        yield n
        n -= 1
    print("(finished)")

rocket = countdown(3)
print(next(rocket))
print("Pia sips her tea.")
print(next(rocket))
print(next(rocket))
print(next(rocket))
