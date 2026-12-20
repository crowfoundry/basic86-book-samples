plan = ["#######",
        "#S....#",
        "#.###.#",
        "#.B#..#",
        "#######"]
directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def resoudre(x, y):
    if plan[y][x] == "#":
        return None
    if plan[y][x] == "B":
        return [(x, y)]
    for dx, dy in directions:
        chemin = resoudre(x + dx, y + dy)
        if chemin is not None:
            return [(x, y)] + chemin
    return None

print(resoudre(1, 1))
