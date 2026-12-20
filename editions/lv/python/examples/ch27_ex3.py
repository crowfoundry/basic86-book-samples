import zm801

traips = ["..###...",
          ".##..##.",
          ".....##.",
          "..####..",
          ".....##.",
          ".##..##.",
          "..####..",
          "........"]

def atskiribas(a, b):
    skaits = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                skaits += 1
    return skaits

for cipars in range(10):
    tirs = zm801.image("digit" + str(cipars))
    d = atskiribas(traips, tirs)
    print(f"{cipars}:{d}", end=" ")
