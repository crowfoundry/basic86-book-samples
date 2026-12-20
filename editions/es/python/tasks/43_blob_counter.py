# RETO: El contador de manchas
# PUNTOS: 20
# LIBRO: 35
# OBJETIVO: La página escaneada de la señora Clavel tiene manchas de tinta. Cuenta
# las manchas (grupos de # que se tocan por arriba, abajo, izquierda o
# derecha) con un relleno recursivo, y escribe cuántas hay, sus tamaños
# de mayor a menor y la mayor.
# ESPERADO:
# Manchas: 6
# Tamaños: 5 5 4 4 2 1
# La mayor: 5
# FIN
# Contar las manchas de tinta
pagina = ["##......#...",
          "##.....###..",
          "........#...",
          "..#.........",
          ".###....##..",
          "..#.....##..",
          "............",
          "#.........##"]

cuadricula = [list(fila) for fila in pagina]
altura = len(cuadricula)
ancho = len(cuadricula[0])


def rellenar(x, y):
    """Marca una mancha entera y devuelve su
    tamaño."""
    # POR HACER: 0 fuera de la página o en una celda
    # que no sea "#"; si no, marca la celda y suma
    # las cuatro vecinas.
    return 1


tamanos = []
for y in range(altura):
    for x in range(ancho):
        if cuadricula[y][x] == "#":
            tamanos.append(rellenar(x, y))
print("Manchas:", len(tamanos))
