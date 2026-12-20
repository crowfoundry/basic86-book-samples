labirints = ["#######",
             "#S....#",
             "#.###.#",
             "#.B#..#",
             "#######"]
virzieni = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def atrisinat(x, y):
    if labirints[y][x] == "#":
        return None
    if labirints[y][x] == "B":
        return [(x, y)]
    for dx, dy in virzieni:
        cels = atrisinat(x + dx, y + dy)
        if cels is not None:
            return [(x, y)] + cels
    return None

print(atrisinat(1, 1))
