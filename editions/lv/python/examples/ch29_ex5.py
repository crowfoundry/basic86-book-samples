def krasot(rezgis, x, y):
    rezgis[y][x] = 1

audekls = [[0] * 3 for _ in range(2)]
krasot(audekls, 1, 0)
print(audekls)
laiki = [41, 38, 45]
print(sorted(laiki), laiki)
print(laiki.sort())
print(laiki)
