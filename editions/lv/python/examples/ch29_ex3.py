rezgis = [[0] * 4 for _ in range(3)]
rezerve = rezgis.copy()
rezgis[0][0] = 1
print("Rezerves 0. rinda:", rezerve[0])
print(rezerve is rezgis,
      rezerve[0] is rezgis[0])
