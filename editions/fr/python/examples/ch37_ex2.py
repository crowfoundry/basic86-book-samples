import zm801

plan = ["###############",
        "#S....#.......#",
        "#.###.#.#######",
        "#.#...#.#...#.#",
        "#.#.###.#.#.#.#",
        "#.#.....#.#...#",
        "#.#######.###.#",
        "#.........#..B#",
        "###############"]
directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
visites = set()

def carre(x, y, couleur):
    zm801.rect(5 + x * 10, 5 + y * 10, 10, 10,
               couleur, fill=True)

def resoudre(x, y):
    if plan[y][x] == "#" or (x, y) in visites:
        return None
    visites.add((x, y))
    carre(x, y, 6)
    zm801.show()
    if plan[y][x] == "B":
        return [(x, y)]
    for dx, dy in directions:
        chemin = resoudre(x + dx, y + dy)
        if chemin is not None:
            return [(x, y)] + chemin
    carre(x, y, 8)
    zm801.show()
    return None

zm801.screen()
for y in range(len(plan)):
    for x in range(len(plan[y])):
        if plan[y][x] == "#":
            carre(x, y, 15)
chemin = resoudre(1, 1)
carre(13, 7, 2)
print("Pas jusqu'à Option :", len(chemin) - 1)
print("Cases essayées :", len(visites))
