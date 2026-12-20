def dipingi(griglia, x, y):
    griglia[y][x] = 1

tela = [[0] * 3 for _ in range(2)]
dipingi(tela, 1, 0)
print(tela)
tempi = [41, 38, 45]
print(sorted(tempi), tempi)
print(tempi.sort())
print(tempi)
