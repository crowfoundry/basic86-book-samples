# RETO: El esquema de punto
# PUNTOS: 15
# LIBRO: 17
# OBJETIVO: Imprime el esquema de rombo de Pía, de 9 por 9, dentro de un marco.
# Una casilla es # cuando su distancia al centro (filas más columnas) es
# exactamente 4, o cuando es el propio centro; si no, es un punto.
# ESPERADO:
# +---------+
# |....#....|
# |...#.#...|
# |..#...#..|
# |.#.....#.|
# |#...#...#|
# |.#.....#.|
# |..#...#..|
# |...#.#...|
# |....#....|
# +---------+
# FIN
# El esquema de rombo de Pía
print("+" + "-" * 9 + "+")
for fila in range(9):
    linea = "|"
    for columna in range(9):
        # POR HACER: # o . para esta casilla.
        linea = linea + "."
    print(linea + "|")
print("+" + "-" * 9 + "+")
