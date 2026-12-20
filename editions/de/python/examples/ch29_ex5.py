def malen(raster, x, y):
    raster[y][x] = 1

leinwand = [[0] * 3 for _ in range(2)]
malen(leinwand, 1, 0)
print(leinwand)
zeiten = [41, 38, 45]
print(sorted(zeiten), zeiten)
print(zeiten.sort())
print(zeiten)
