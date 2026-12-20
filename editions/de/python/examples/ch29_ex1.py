raster = [[0] * 8] * 8
raster[2][5] = 1
for reihe in raster:
    print("".join(str(p) for p in reihe))
