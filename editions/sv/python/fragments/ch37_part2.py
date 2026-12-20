besokta = set()

def los(x, y):
    if labyrint[y][x] == "#":
        return None
    if (x, y) in besokta:
        return None
    besokta.add((x, y))
