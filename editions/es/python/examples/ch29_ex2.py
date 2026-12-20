cuadricula = [[0] * 8 for _ in range(8)]
cuadricula[2][5] = 1
print(cuadricula[0] is cuadricula[7])
print([fila[5] for fila in cuadricula])
