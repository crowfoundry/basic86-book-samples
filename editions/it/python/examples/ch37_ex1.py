mappa = ["#######",
         "#S....#",
         "#.###.#",
         "#.B#..#",
         "#######"]
direzioni = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def risolvi(x, y):
    if mappa[y][x] == "#":
        return None
    if mappa[y][x] == "B":
        return [(x, y)]
    for dx, dy in direzioni:
        percorso = risolvi(x + dx, y + dy)
        if percorso is not None:
            return [(x, y)] + percorso
    return None

print(risolvi(1, 1))
