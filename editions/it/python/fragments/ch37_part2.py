visti = set()

def risolvi(x, y):
    if mappa[y][x] == "#" or (x, y) in visti:
        return None
    visti.add((x, y))
