import zm801

labyrint = ["###############",
            "#S....#.......#",
            "#.###.#.#######",
            "#.#...#.#...#.#",
            "#.#.###.#.#.#.#",
            "#.#.....#.#...#",
            "#.#######.###.#",
            "#.........#..B#",
            "###############"]
riktningar = [(1, 0), (0, 1), (-1, 0), (0, -1)]
besokta = set()

def ruta(x, y, farg):
    zm801.rect(5 + x * 10, 5 + y * 10, 10, 10,
               farg, fill=True)

def los(x, y):
    if labyrint[y][x] == "#":
        return None
    if (x, y) in besokta:
        return None
    besokta.add((x, y))
    ruta(x, y, 6)
    zm801.show()
    if labyrint[y][x] == "B":
        return [(x, y)]
    for dx, dy in riktningar:
        vag = los(x + dx, y + dy)
        if vag is not None:
            return [(x, y)] + vag
    ruta(x, y, 8)
    zm801.show()
    return None

zm801.screen()
for y in range(len(labyrint)):
    for x in range(len(labyrint[y])):
        if labyrint[y][x] == "#":
            ruta(x, y, 15)
vag = los(1, 1)
ruta(13, 7, 2)
print("Steg till Option:", len(vag) - 1)
print("Provade rutor:", len(besokta))
