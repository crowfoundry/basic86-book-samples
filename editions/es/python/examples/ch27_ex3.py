import zm801

borron = ["..###...",
          ".##..##.",
          ".....##.",
          "..####..",
          ".....##.",
          ".##..##.",
          "..####..",
          "........"]

def diferencias(a, b):
    recuento = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                recuento += 1
    return recuento

for cifra in range(10):
    limpia = zm801.image("digit" + str(cifra))
    d = diferencias(borron, limpia)
    print(f"{cifra}:{d}", end=" ")
