sida = ["##.....#....",
        "##....###...",
        ".......#..#.",
        "..........##",
        ".##.....###.",
        "..#........."]
rutnat = [list(rad) for rad in sida]

def fyll(x, y, markering):
    if y < 0 or y >= len(rutnat):
        return 0
    if x < 0 or x >= len(rutnat[y]):
        return 0
    if rutnat[y][x] != "#":
        return 0
    rutnat[y][x] = markering
    m = markering
    return (1 + fyll(x + 1, y, m)
              + fyll(x - 1, y, m)
              + fyll(x, y + 1, m)
              + fyll(x, y - 1, m))

bokstaver = "ABCDEFGHIJ"
storlekar = []
for y in range(len(rutnat)):
    for x in range(len(rutnat[y])):
        if rutnat[y][x] == "#":
            m = bokstaver[len(storlekar)]
            storlekar.append(fyll(x, y, m))
for rad in rutnat:
    print("".join(rad))
print("Plumpar:", len(storlekar))
print("Storlekar:", storlekar)
