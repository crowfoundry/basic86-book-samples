labyrinth = ["#######",
             "#S....#",
             "#.###.#",
             "#.B#..#",
             "#######"]
richtungen = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def loesen(x, y):
    if labyrinth[y][x] == "#":
        return None
    if labyrinth[y][x] == "B":
        return [(x, y)]
    for dx, dy in richtungen:
        weg = loesen(x + dx, y + dy)
        if weg is not None:
            return [(x, y)] + weg
    return None

print(loesen(1, 1))
