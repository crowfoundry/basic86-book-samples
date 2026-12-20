# AUFGABE: Der Kleckszähler
# PUNKTE: 20
# BUCH: 35
# ZIEL: Auf Frau Schlüssels gescannter Seite sind Tintenkleckse. Zähl die
# Kleckse (Gruppen von #, die sich oben, unten, links oder rechts
# berühren) mit einem rekursiven Füllen und gib aus, wie viele es sind,
# ihre Größen von groß nach klein und den größten.
# ERWARTET:
# Kleckse: 6
# Größen: 5 5 4 4 2 1
# Der größte: 5
# ENDE
# Die Tintenkleckse zählen
seite = ["##......#...",
         "##.....###..",
         "........#...",
         "..#.........",
         ".###....##..",
         "..#.....##..",
         "............",
         "#.........##"]

raster = [list(reihe) for reihe in seite]
hoehe = len(raster)
breite = len(raster[0])


def fuellen(x, y):
    """Markiert einen Klecks, gibt seine
    Größe zurück."""
    # TODO: 0 außerhalb der Seite oder auf
    # einem Feld ohne "#". Sonst markieren und
    # die vier Nachbarn dazuzählen.
    return 1


groessen = []
for y in range(hoehe):
    for x in range(breite):
        if raster[y][x] == "#":
            groessen.append(fuellen(x, y))
print("Kleckse:", len(groessen))
