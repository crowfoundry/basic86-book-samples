cuadricula = [[0] * 4 for _ in range(3)]
copia = cuadricula.copy()
cuadricula[0][0] = 1
print("Copia, fila 0:", copia[0])
print(copia is cuadricula,
      copia[0] is cuadricula[0])
