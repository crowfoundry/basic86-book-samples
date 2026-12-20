cuadricula = [[0] * 4 for _ in range(3)]
copia = [fila[:] for fila in cuadricula]
cuadricula[0][0] = 1
print("Original, fila 0:", cuadricula[0])
print("Copia, fila 0:   ", copia[0])
