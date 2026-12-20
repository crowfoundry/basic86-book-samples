# Der Figureneditor, mit acht echten Reihen.
# [[0] * 8] * 8 wäre eine Reihe, acht Schilder.
raster = [[0] * 8 for reihe in range(8)]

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

# jede Reihe kopieren, nicht nur die äußere
kopie = [reihe[:] for reihe in raster]
kopie[0][1] = 1  # nur die Kopie bemalen
print("Kopie hat eigene Reihen:",
      raster[0][1] == 0)
