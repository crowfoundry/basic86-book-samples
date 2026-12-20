# AUFGABE: Der Fehler im Figureneditor
# PUNKTE: 15
# BUCH: 29
# ZIEL: Edgars Editor macht mit [[0] * 8] * 8 ein leeres Raster von 8 mal 8
# und malt die Diagonale, aber das ganze Bild füllt sich. Bau das Raster
# aus getrennten Reihen, mal die Diagonale, gib sie mit # und . aus,
# zähl die bemalten Pixel und zeig den Kopietest.
# ERWARTET:
# #.......
# .#......
# ..#.....
# ...#....
# ....#...
# .....#..
# ......#.
# .......#
# Bemalt: 8
# Kopie hat eigene Reihen: True
# ENDE
# Edgars Figureneditor
raster = [[0] * 8] * 8

for i in range(8):
    raster[i][i] = 1  # die Diagonale malen

bemalt = 0
for reihe in raster:
    zeile = ""
    for pixel in reihe:
        if pixel == 1:
            zeile += "#"
            bemalt += 1
        else:
            zeile += "."
    print(zeile)
print("Bemalt:", bemalt)
# TODO: Kopier das Raster Reihe für Reihe, mal die
# Kopie in Reihe 0, Spalte 1 an und gib den
# Kopietest aus.
