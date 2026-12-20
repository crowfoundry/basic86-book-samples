# Contar las manchas de tinta de una página
# escaneada.
pagina = ["##......#...",
          "##.....###..",
          "........#...",
          "..#.........",
          ".###....##..",
          "..#.....##..",
          "............",
          "#.........##"]

# el texto no se puede cambiar, así que
# hacemos una cuadrícula de listas que
# rellenar pueda marcar
cuadricula = [list(fila) for fila in pagina]
altura = len(cuadricula)
ancho = len(cuadricula[0])


def rellenar(x, y):
    """Marca una mancha entera y devuelve su
    tamaño."""
    if not 0 <= x < ancho:
        return 0  # fuera de la página
    if not 0 <= y < altura:
        return 0
    if cuadricula[y][x] != "#":
        return 0  # vacía, o ya marcada
    cuadricula[y][x] = "o"  # contada
    return (1 + rellenar(x + 1, y)
            + rellenar(x - 1, y)
            + rellenar(x, y + 1)
            + rellenar(x, y - 1))


tamanos = []
for y in range(altura):
    for x in range(ancho):
        if cuadricula[y][x] == "#":
            tamanos.append(rellenar(x, y))

tamanos.sort(reverse=True)
print("Manchas:", len(tamanos))
print("Tamaños:",
      " ".join(str(t) for t in tamanos))
print("La mayor:", tamanos[0])
