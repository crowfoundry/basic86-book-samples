pagina = ["##.....#....",
          "##....###...",
          ".......#..#.",
          "..........##",
          ".##.....###.",
          "..#........."]
griglia = [list(riga) for riga in pagina]

def riempi(x, y, segno):
    if y < 0 or y >= len(griglia):
        return 0
    if x < 0 or x >= len(griglia[y]):
        return 0
    if griglia[y][x] != "#":
        return 0
    griglia[y][x] = segno
    return (1 + riempi(x + 1, y, segno)
              + riempi(x - 1, y, segno)
              + riempi(x, y + 1, segno)
              + riempi(x, y - 1, segno))

lettere = "ABCDEFGHIJ"
misure = []
for y in range(len(griglia)):
    for x in range(len(griglia[y])):
        if griglia[y][x] == "#":
            segno = lettere[len(misure)]
            misure.append(riempi(x, y, segno))
for riga in griglia:
    print("".join(riga))
print("Macchie:", len(misure), "misure:",
      misure)
