import zm801

klecks = ["..###...",
          ".##..##.",
          ".....##.",
          "..####..",
          ".....##.",
          ".##..##.",
          "..####..",
          "........"]

def unterschiede(a, b):
    anzahl = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                anzahl += 1
    return anzahl

for ziffer in range(10):
    sauber = zm801.image("digit" + str(ziffer))
    d = unterschiede(klecks, sauber)
    print(f"{ziffer}:{d}", end=" ")
