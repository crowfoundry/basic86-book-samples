visites = set()

def resoudre(x, y):
    if plan[y][x] == "#" or (x, y) in visites:
        return None
    visites.add((x, y))
