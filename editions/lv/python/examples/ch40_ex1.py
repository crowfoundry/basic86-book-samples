def dzivs(r, x, y):
    if y < 0 or y >= len(r):
        return False
    if x < 0 or x >= len(r[y]):
        return False
    return r[y][x] == "#"

def kaimini(r, x, y):
    skaits = 0
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if (dx, dy) != (0, 0):
                if dzivs(r, x + dx, y + dy):
                    skaits += 1
    return skaits

def solis(r):
    jauns = []
    for y in range(len(r)):
        rinda = ""
        for x in range(len(r[y])):
            n = kaimini(r, x, y)
            ir_dzivs = dzivs(r, x, y)
            if n == 3 or (n == 2 and ir_dzivs):
                rinda += "#"
            else:
                rinda += "."
        jauns.append(rinda)
    return jauns

rezgis = [".....", ".....", ".###.",
          ".....", "....."]
saglabatie = []
for paaudze in range(3):
    saglabatie.append(rezgis)
    rezgis = solis(rezgis)
for y in range(len(rezgis)):
    rindas = [viens[y] for viens in saglabatie]
    print("   ".join(rindas))
