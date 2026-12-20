import zm801

tache = ["..###...",
         ".##..##.",
         ".....##.",
         "..####..",
         ".....##.",
         ".##..##.",
         "..####..",
         "........"]

def differences(a, b):
    nombre = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                nombre += 1
    return nombre

for chiffre in range(10):
    net = zm801.image("digit" + str(chiffre))
    d = differences(tache, net)
    print(f"{chiffre}:{d}", end=" ")
