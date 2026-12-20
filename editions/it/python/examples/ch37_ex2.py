import zm801

mappa = ["###############",
         "#S....#.......#",
         "#.###.#.#######",
         "#.#...#.#...#.#",
         "#.#.###.#.#.#.#",
         "#.#.....#.#...#",
         "#.#######.###.#",
         "#.........#..B#",
         "###############"]
direzioni = [(1, 0), (0, 1), (-1, 0), (0, -1)]
visti = set()

def quadrato(x, y, colore):
    zm801.rect(5 + x * 10, 5 + y * 10, 10, 10,
               colore, fill=True)

def risolvi(x, y):
    if mappa[y][x] == "#" or (x, y) in visti:
        return None
    visti.add((x, y))
    quadrato(x, y, 6)
    zm801.show()
    if mappa[y][x] == "B":
        return [(x, y)]
    for dx, dy in direzioni:
        percorso = risolvi(x + dx, y + dy)
        if percorso is not None:
            return [(x, y)] + percorso
    quadrato(x, y, 8)
    zm801.show()
    return None

zm801.screen()
for y in range(len(mappa)):
    for x in range(len(mappa[y])):
        if mappa[y][x] == "#":
            quadrato(x, y, 15)
percorso = risolvi(1, 1)
quadrato(13, 7, 2)
print("Passi verso Option:", len(percorso) - 1)
print("Quadrati provati:", len(visti))
