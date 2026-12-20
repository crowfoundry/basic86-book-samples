import zm801

laberinto = ["###############",
             "#S....#.......#",
             "#.###.#.#######",
             "#.#...#.#...#.#",
             "#.#.###.#.#.#.#",
             "#.#.....#.#...#",
             "#.#######.###.#",
             "#.........#..B#",
             "###############"]
direcciones = [(1, 0), (0, 1),
               (-1, 0), (0, -1)]
visitadas = set()

def casilla(x, y, color):
    zm801.rect(5 + x * 10, 5 + y * 10, 10, 10,
               color, fill=True)

def resolver(x, y):
    if (laberinto[y][x] == "#"
            or (x, y) in visitadas):
        return None
    visitadas.add((x, y))
    casilla(x, y, 6)
    zm801.show()
    if laberinto[y][x] == "B":
        return [(x, y)]
    for dx, dy in direcciones:
        camino = resolver(x + dx, y + dy)
        if camino is not None:
            return [(x, y)] + camino
    casilla(x, y, 8)
    zm801.show()
    return None

zm801.screen()
for y in range(len(laberinto)):
    for x in range(len(laberinto[y])):
        if laberinto[y][x] == "#":
            casilla(x, y, 15)
camino = resolver(1, 1)
casilla(13, 7, 2)
print("Pasos hasta Option:", len(camino) - 1)
print("Casillas probadas:", len(visitadas))
