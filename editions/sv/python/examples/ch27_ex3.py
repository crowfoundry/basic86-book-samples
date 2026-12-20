import zm801

flack = ["..###...",
         ".##..##.",
         ".....##.",
         "..####..",
         ".....##.",
         ".##..##.",
         "..####..",
         "........"]

def skillnader(a, b):
    antal = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                antal += 1
    return antal

for siffra in range(10):
    ren = zm801.image("digit" + str(siffra))
    d = skillnader(flack, ren)
    print(f"{siffra}:{d}", end=" ")
