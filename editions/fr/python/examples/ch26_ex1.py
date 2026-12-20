point = (80, 50)
x, y = point
print("x vaut", x, "et y vaut", y)
print(divmod(17, 5))

def froid_et_chaud(releves):
    return min(releves), max(releves)

bas, haut = froid_et_chaud([5, 3, 8, 11])
print(bas, haut)
