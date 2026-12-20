visitadas = set()

def resolver(x, y):
    if (laberinto[y][x] == "#"
            or (x, y) in visitadas):
        return None
    visitadas.add((x, y))
