def vivante(grille, x, y):
    if y < 0 or y >= len(grille):
        return False
    if x < 0 or x >= len(grille[y]):
        return False
    return grille[y][x] == "#"

def voisines(grille, x, y):
    nombre = 0
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if vivante(grille, x + dx, y + dy):
                nombre += 1
    if vivante(grille, x, y):
        nombre -= 1
    return nombre

def etape(grille):
    nouvelle = []
    for y in range(len(grille)):
        rangee = ""
        for x in range(len(grille[y])):
            n = voisines(grille, x, y)
            vit = vivante(grille, x, y)
            if n == 3 or (n == 2 and vit):
                rangee += "#"
            else:
                rangee += "."
        nouvelle.append(rangee)
    return nouvelle

grille = [".....", ".....", ".###.",
          ".....", "....."]
gardees = []
for generation in range(3):
    gardees.append(grille)
    grille = etape(grille)
for y in range(len(grille)):
    rangees = [une[y] for une in gardees]
    print("   ".join(rangees))
