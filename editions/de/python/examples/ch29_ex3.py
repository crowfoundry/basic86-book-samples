raster = [[0] * 4 for _ in range(3)]
sicherung = raster.copy()
raster[0][0] = 1
print("Sicherung Reihe 0:", sicherung[0])
print(sicherung is raster,
      sicherung[0] is raster[0])
