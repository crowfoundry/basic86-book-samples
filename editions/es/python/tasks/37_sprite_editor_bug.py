# RETO: El fallo del editor de figuras
# PUNTOS: 15
# LIBRO: 29
# OBJETIVO: El editor de Edgar crea una cuadrícula vacía de 8 por 8 con [[0] * 8]
# * 8 y pinta la diagonal, pero se llena todo el dibujo. Crea la
# cuadrícula con filas separadas, pinta la diagonal, escríbela con # y
# ., cuenta los píxeles pintados y muestra la prueba de la copia.
# ESPERADO:
# #.......
# .#......
# ..#.....
# ...#....
# ....#...
# .....#..
# ......#.
# .......#
# Pintados: 8
# La copia tiene sus propias filas: True
# FIN
# El editor de figuras de Edgar
cuadricula = [[0] * 8] * 8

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
# POR HACER: copia la cuadrícula fila a fila,
# pinta la copia en la fila 0, columna 1, y
# escribe la prueba de la copia.
