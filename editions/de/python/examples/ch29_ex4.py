raster = [[0] * 4 for _ in range(3)]
sicherung = [reihe[:] for reihe in raster]
raster[0][0] = 1
print("Raster Reihe 0:   ", raster[0])
print("Sicherung Reihe 0:", sicherung[0])
