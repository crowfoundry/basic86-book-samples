import zm801

macchia = ["..###...",
           ".##..##.",
           ".....##.",
           "..####..",
           ".....##.",
           ".##..##.",
           "..####..",
           "........"]

def differenze(a, b):
    numero = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                numero += 1
    return numero

for cifra in range(10):
    pulita = zm801.image("digit" + str(cifra))
    d = differenze(macchia, pulita)
    print(f"{cifra}:{d}", end=" ")
