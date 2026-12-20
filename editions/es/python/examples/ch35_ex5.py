pagina = ["##.....#....",
          "##....###...",
          ".......#..#.",
          "..........##",
          ".##.....###.",
          "..#........."]
cuadricula = [list(fila) for fila in pagina]

def rellenar(x, y, marca):
    if y < 0 or y >= len(cuadricula):
        return 0
    if x < 0 or x >= len(cuadricula[y]):
        return 0
    if cuadricula[y][x] != "#":
        return 0
    cuadricula[y][x] = marca
    return (1 + rellenar(x + 1, y, marca)
              + rellenar(x - 1, y, marca)
              + rellenar(x, y + 1, marca)
              + rellenar(x, y - 1, marca))

letras = "ABCDEFGHIJ"
tamanos = []
for y in range(len(cuadricula)):
    for x in range(len(cuadricula[y])):
        if cuadricula[y][x] == "#":
            marca = letras[len(tamanos)]
            tamanos.append(rellenar(x, y,
                                    marca))
for fila in cuadricula:
    print("".join(fila))
print("Manchas:", len(tamanos),
      "tamaños:", tamanos)
