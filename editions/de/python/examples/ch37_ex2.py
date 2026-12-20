import zm801

labyrinth = ["###############",
             "#S....#.......#",
             "#.###.#.#######",
             "#.#...#.#...#.#",
             "#.#.###.#.#.#.#",
             "#.#.....#.#...#",
             "#.#######.###.#",
             "#.........#..B#",
             "###############"]
richtungen = [(1, 0), (0, 1), (-1, 0), (0, -1)]
besucht = set()

def quadrat(x, y, farbe):
    zm801.rect(5 + x * 10, 5 + y * 10, 10, 10,
               farbe, fill=True)

def loesen(x, y):
    if (labyrinth[y][x] == "#"
            or (x, y) in besucht):
        return None
    besucht.add((x, y))
    quadrat(x, y, 6)
    zm801.show()
    if labyrinth[y][x] == "B":
        return [(x, y)]
    for dx, dy in richtungen:
        weg = loesen(x + dx, y + dy)
        if weg is not None:
            return [(x, y)] + weg
    quadrat(x, y, 8)
    zm801.show()
    return None

zm801.screen()
for y in range(len(labyrinth)):
    for x in range(len(labyrinth[y])):
        if labyrinth[y][x] == "#":
            quadrat(x, y, 15)
weg = loesen(1, 1)
quadrat(13, 7, 2)
print("Schritte bis Option:", len(weg) - 1)
print("Probierte Felder:", len(besucht))
