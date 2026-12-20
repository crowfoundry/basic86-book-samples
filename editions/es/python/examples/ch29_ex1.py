cuadricula = [[0] * 8] * 8
cuadricula[2][5] = 1
for fila in cuadricula:
    print("".join(str(p) for p in fila))
