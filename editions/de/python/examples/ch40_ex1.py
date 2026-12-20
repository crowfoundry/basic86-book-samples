def lebendig(raster, x, y):
    if y < 0 or y >= len(raster):
        return False
    if x < 0 or x >= len(raster[y]):
        return False
    return raster[y][x] == "#"

def nachbarn(raster, x, y):
    anzahl = 0
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if (dx, dy) != (0, 0):
                if lebendig(raster, x + dx,
                            y + dy):
                    anzahl += 1
    return anzahl

def schritt(raster):
    neu = []
    for y in range(len(raster)):
        reihe = ""
        for x in range(len(raster[y])):
            n = nachbarn(raster, x, y)
            leben = lebendig(raster, x, y)
            if n == 3 or (n == 2 and leben):
                reihe += "#"
            else:
                reihe += "."
        neu.append(reihe)
    return neu

raster = [".....", ".....", ".###.",
          ".....", "....."]
gespeichert = []
for generation in range(3):
    gespeichert.append(raster)
    raster = schritt(raster)
for y in range(len(raster)):
    reihen = [eins[y] for eins in gespeichert]
    print("   ".join(reihen))
