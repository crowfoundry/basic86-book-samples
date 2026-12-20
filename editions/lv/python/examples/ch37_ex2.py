import zm801

labirints = ["###############",
             "#S....#.......#",
             "#.###.#.#######",
             "#.#...#.#...#.#",
             "#.#.###.#.#.#.#",
             "#.#.....#.#...#",
             "#.#######.###.#",
             "#.........#..B#",
             "###############"]
virzieni = [(1, 0), (0, 1), (-1, 0), (0, -1)]
apmekleti = set()

def kvadrats(x, y, krasa):
    zm801.rect(5 + x * 10, 5 + y * 10, 10, 10,
               krasa, fill=True)

def atrisinat(x, y):
    if (labirints[y][x] == "#"
            or (x, y) in apmekleti):
        return None
    apmekleti.add((x, y))
    kvadrats(x, y, 6)
    zm801.show()
    if labirints[y][x] == "B":
        return [(x, y)]
    for dx, dy in virzieni:
        cels = atrisinat(x + dx, y + dy)
        if cels is not None:
            return [(x, y)] + cels
    kvadrats(x, y, 8)
    zm801.show()
    return None

zm801.screen()
for y in range(len(labirints)):
    for x in range(len(labirints[y])):
        if labirints[y][x] == "#":
            kvadrats(x, y, 15)
cels = atrisinat(1, 1)
kvadrats(13, 7, 2)
print("Soļi līdz Opcijai:", len(cels) - 1)
print("Izmēģināti lauciņi:", len(apmekleti))
