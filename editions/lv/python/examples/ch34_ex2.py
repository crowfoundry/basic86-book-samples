def atskaitit(n):
    print("(sāku)")
    while n > 0:
        yield n
        n -= 1
    print("(beidzu)")

rakete = atskaitit(3)
print(next(rakete))
print("Pija iemalko tēju.")
print(next(rakete))
print(next(rakete))
print(next(rakete))
