besucht = set()

def loesen(x, y):
    if (labyrinth[y][x] == "#"
            or (x, y) in besucht):
        return None
    besucht.add((x, y))
