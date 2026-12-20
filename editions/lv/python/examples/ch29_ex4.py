rezgis = [[0] * 4 for _ in range(3)]
rezerve = [rinda[:] for rinda in rezgis]
rezgis[0][0] = 1
print("Režģa 0. rinda:   ", rezgis[0])
print("Rezerves 0. rinda:", rezerve[0])
