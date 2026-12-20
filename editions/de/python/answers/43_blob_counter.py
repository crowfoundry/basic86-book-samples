# Die Tintenkleckse auf einer gescannten Seite
# zählen.
seite = ["##......#...",
         "##.....###..",
         "........#...",
         "..#.........",
         ".###....##..",
         "..#.....##..",
         "............",
         "#.........##"]

# Text lässt sich nicht ändern, also bauen wir
# ein Raster aus Listen, das fuellen markiert
raster = [list(reihe) for reihe in seite]
hoehe = len(raster)
breite = len(raster[0])


def fuellen(x, y):
    """Markiert einen Klecks, gibt seine
    Größe zurück."""
    if not 0 <= x < breite:
        return 0  # außerhalb der Seite
    if not 0 <= y < hoehe:
        return 0
    if raster[y][x] != "#":
        return 0  # leer oder schon markiert
    raster[y][x] = "o"  # gezählt
    return (1 + fuellen(x + 1, y)
            + fuellen(x - 1, y)
            + fuellen(x, y + 1)
            + fuellen(x, y - 1))


groessen = []
for y in range(hoehe):
    for x in range(breite):
        if raster[y][x] == "#":
            groessen.append(fuellen(x, y))

groessen.sort(reverse=True)
print("Kleckse:", len(groessen))
print("Größen:",
      " ".join(str(g) for g in groessen))
print("Der größte:", groessen[0])
