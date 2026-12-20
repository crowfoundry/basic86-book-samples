# El editor de figuras, con ocho filas de
# verdad. [[0] * 8] * 8 sería una sola fila
# con ocho etiquetas.
cuadricula = [[0] * 8 for fila in range(8)]

for i in range(8):
    cuadricula[i][i] = 1  # pinta la diagonal

pintados = 0
for fila in cuadricula:
    linea = ""
    for pixel in fila:
        if pixel == 1:
            linea += "#"
            pintados += 1
        else:
            linea += "."
    print(linea)
print("Pintados:", pintados)

# copia cada fila, no solo la lista de fuera
copia = [fila[:] for fila in cuadricula]
copia[0][1] = 1  # pinta solo la copia
print("La copia tiene sus propias filas:",
      cuadricula[0][1] == 0)
