# RETO: El corredor del laberinto
# PUNTOS: 20
# LIBRO: 37
# OBJETIVO: Encuentra el camino desde la puerta S hasta Option, la B, con una
# función recursiva resolver(x, y) que prueba derecha, abajo, izquierda
# y arriba, marca el camino con * y desmarca los callejones sin salida.
# Escribe el laberinto resuelto y los pasos, y dibújalo: paredes en
# blanco, camino y puerta en naranja, Option en verde, celdas de 10
# píxeles desde (35, 15).
# ESPERADO:
# #########
# #S**#***#
# #.#*#*#*#
# #.#***#*#
# #.#####*#
# #...#..B#
# #########
# Pasos: 14
# FIN
# El corredor del laberinto
import zm801

plano = ["#########",
         "#S..#...#",
         "#.#.#.#.#",
         "#.#...#.#",
         "#.#####.#",
         "#...#..B#",
         "#########"]
laberinto = [list(fila) for fila in plano]


def resolver(x, y):
    """True si se llega a B desde (x, y)."""
    # POR HACER: True en la B, False en una pared
    # o en una celda marcada; marca y prueba
    # derecha, abajo, izquierda y arriba; si nada
    # funciona, desmarca y devuelve False.
    return False


laberinto[1][1] = "."  # la puerta es suelo al buscar
resolver(1, 1)
laberinto[1][1] = "S"
for fila in laberinto:
    print("".join(fila))
