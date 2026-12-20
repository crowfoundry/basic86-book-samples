def pintar(cuadricula, x, y):
    cuadricula[y][x] = 1

lienzo = [[0] * 3 for _ in range(2)]
pintar(lienzo, 1, 0)
print(lienzo)
tiempos = [41, 38, 45]
print(sorted(tiempos), tiempos)
print(tiempos.sort())
print(tiempos)
