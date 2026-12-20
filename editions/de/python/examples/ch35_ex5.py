seite = ["##.....#....",
         "##....###...",
         ".......#..#.",
         "..........##",
         ".##.....###.",
         "..#........."]
raster = [list(reihe) for reihe in seite]

def fuellen(x, y, zeichen):
    if y < 0 or y >= len(raster):
        return 0
    if x < 0 or x >= len(raster[y]):
        return 0
    if raster[y][x] != "#":
        return 0
    raster[y][x] = zeichen
    return (1 + fuellen(x + 1, y, zeichen)
              + fuellen(x - 1, y, zeichen)
              + fuellen(x, y + 1, zeichen)
              + fuellen(x, y - 1, zeichen))

buchstaben = "ABCDEFGHIJ"
groessen = []
for y in range(len(raster)):
    for x in range(len(raster[y])):
        if raster[y][x] == "#":
            zeichen = buchstaben[len(groessen)]
            groesse = fuellen(x, y, zeichen)
            groessen.append(groesse)
for reihe in raster:
    print("".join(reihe))
print("Kleckse:", len(groessen),
      "Größen:", groessen)
