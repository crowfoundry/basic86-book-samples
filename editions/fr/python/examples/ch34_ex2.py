def compte_a_rebours(n):
    print("(c'est parti)")
    while n > 0:
        yield n
        n -= 1
    print("(terminé)")

fusee = compte_a_rebours(3)
print(next(fusee))
print("Pia boit une gorgée de thé.")
print(next(fusee))
print(next(fusee))
print(next(fusee))
