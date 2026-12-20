apmekleti = set()

def atrisinat(x, y):
    if (labirints[y][x] == "#"
            or (x, y) in apmekleti):
        return None
    apmekleti.add((x, y))
