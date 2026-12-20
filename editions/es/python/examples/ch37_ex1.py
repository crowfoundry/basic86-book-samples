laberinto = ["#######",
             "#S....#",
             "#.###.#",
             "#.B#..#",
             "#######"]
direcciones = [(1, 0), (0, 1),
               (-1, 0), (0, -1)]

def resolver(x, y):
    if laberinto[y][x] == "#":
        return None
    if laberinto[y][x] == "B":
        return [(x, y)]
    for dx, dy in direcciones:
        camino = resolver(x + dx, y + dy)
        if camino is not None:
            return [(x, y)] + camino
    return None

print(resolver(1, 1))
