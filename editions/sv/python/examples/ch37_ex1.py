labyrint = ["#######",
            "#S....#",
            "#.###.#",
            "#.B#..#",
            "#######"]
riktningar = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def los(x, y):
    if labyrint[y][x] == "#":
        return None
    if labyrint[y][x] == "B":
        return [(x, y)]
    for dx, dy in riktningar:
        vag = los(x + dx, y + dy)
        if vag is not None:
            return [(x, y)] + vag
    return None

print(los(1, 1))
