# El corredor del laberinto: de la puerta S
# a Option B, probando y volviendo atrás.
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
    if laberinto[y][x] == "B":
        return True
    if laberinto[y][x] != ".":
        return False  # una pared, o ya pasé
    laberinto[y][x] = "*"  # camino, de momento
    # prueba derecha y abajo, luego
    # izquierda y arriba
    if resolver(x + 1, y):
        return True
    if resolver(x, y + 1):
        return True
    if resolver(x - 1, y):
        return True
    if resolver(x, y - 1):
        return True
    laberinto[y][x] = "."  # sin salida: atrás
    return False


# la puerta es suelo mientras buscamos
laberinto[1][1] = "."
resolver(1, 1)
laberinto[1][1] = "S"

pasos = 1  # el último paso, sobre la B
for fila in laberinto:
    print("".join(fila))
    pasos += fila.count("*")
print("Pasos:", pasos)

zm801.screen()
colores = {"#": 15, "*": 6, "S": 6, "B": 2}
for y in range(len(laberinto)):
    for x in range(len(laberinto[y])):
        celda = laberinto[y][x]
        if celda in colores:
            izquierda = 35 + x * 10
            arriba = 15 + y * 10
            color = colores[celda]
            zm801.rect(izquierda, arriba,
                       10, 10, color,
                       fill=True)
