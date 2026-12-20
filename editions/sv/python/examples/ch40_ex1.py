def levande(rutnat, x, y):
    if y < 0 or y >= len(rutnat):
        return False
    if x < 0 or x >= len(rutnat[y]):
        return False
    return rutnat[y][x] == "#"

def grannar(rutnat, x, y):
    antal = 0
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            nx, ny = x + dx, y + dy
            if (dx, dy) != (0, 0):
                if levande(rutnat, nx, ny):
                    antal += 1
    return antal

def steg(rutnat):
    ny = []
    for y in range(len(rutnat)):
        rad = ""
        for x in range(len(rutnat[y])):
            n = grannar(rutnat, x, y)
            lever = levande(rutnat, x, y)
            if n == 3 or (n == 2 and lever):
                rad += "#"
            else:
                rad += "."
        ny.append(rad)
    return ny

rutnat = [".....", ".....", ".###.",
          ".....", "....."]
sparade = []
for generation in range(3):
    sparade.append(rutnat)
    rutnat = steg(rutnat)
for y in range(len(rutnat)):
    rader = [en[y] for en in sparade]
    print("   ".join(rader))
