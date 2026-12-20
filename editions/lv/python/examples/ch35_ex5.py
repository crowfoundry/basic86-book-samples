lapa = ["##.....#....",
        "##....###...",
        ".......#..#.",
        "..........##",
        ".##.....###.",
        "..#........."]
rezgis = [list(rinda) for rinda in lapa]

def aizpildit(x, y, zime):
    if y < 0 or y >= len(rezgis):
        return 0
    if x < 0 or x >= len(rezgis[y]):
        return 0
    if rezgis[y][x] != "#":
        return 0
    rezgis[y][x] = zime
    return (1 + aizpildit(x + 1, y, zime)
              + aizpildit(x - 1, y, zime)
              + aizpildit(x, y + 1, zime)
              + aizpildit(x, y - 1, zime))

burti = "ABCDEFGHIJ"
izmeri = []
for y in range(len(rezgis)):
    for x in range(len(rezgis[y])):
        if rezgis[y][x] == "#":
            zime = burti[len(izmeri)]
            n = aizpildit(x, y, zime)
            izmeri.append(n)
for rinda in rezgis:
    print("".join(rinda))
print("Traipi:", len(izmeri),
      "izmēri:", izmeri)
