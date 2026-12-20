def mala(rutnat, x, y):
    rutnat[y][x] = 1

duk = [[0] * 3 for _ in range(2)]
mala(duk, 1, 0)
print(duk)
tider = [41, 38, 45]
print(sorted(tider), tider)
print(tider.sort())
print(tider)
