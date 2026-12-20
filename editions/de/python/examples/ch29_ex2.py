raster = [[0] * 8 for _ in range(8)]
raster[2][5] = 1
print(raster[0] is raster[7])
print([reihe[5] for reihe in raster])
