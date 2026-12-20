def videjais(atzimes):
    return sum(atzimes) // len(atzimes)

assert videjais([4, 6]) == 5, "4 un 6"
assert videjais([9]) == 9, "tikai 9"
assert videjais([1, 2]) == 1.5, "1 un 2"
print("Visas pārbaudes izturētas.")
