def countdown(n):
    print("(los geht's)")
    while n > 0:
        yield n
        n -= 1
    print("(fertig)")

rakete = countdown(3)
print(next(rakete))
print("Pia nippt an ihrem Tee.")
print(next(rakete))
print(next(rakete))
print(next(rakete))
