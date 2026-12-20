rezgis = [[0] * 8 for _ in range(8)]
rezgis[2][5] = 1
print(rezgis[0] is rezgis[7])
print([rinda[5] for rinda in rezgis])
