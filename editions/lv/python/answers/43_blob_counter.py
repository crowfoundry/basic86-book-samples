# Tintes traipu skaitīšana ieskenētā lapā.
lapa = ["##......#...",
        "##.....###..",
        "........#...",
        "..#.........",
        ".###....##..",
        "..#.....##..",
        "............",
        "#.........##"]

# tekstu mainīt nevar, tāpēc uztaisām sarakstu
# režģi, ko aizpildit var atzīmēt
rezgis = [list(rinda) for rinda in lapa]
augstums = len(rezgis)
platums = len(rezgis[0])


def aizpildit(x, y):
    """Atzīmē visu traipu, atdod tā izmēru."""
    if not 0 <= x < platums:
        return 0  # ārpus lapas
    if not 0 <= y < augstums:
        return 0
    if rezgis[y][x] != "#":
        return 0  # tukšs vai jau atzīmēts
    rezgis[y][x] = "o"  # saskaitīts
    return (1 + aizpildit(x + 1, y)
            + aizpildit(x - 1, y)
            + aizpildit(x, y + 1)
            + aizpildit(x, y - 1))


izmeri = []
for y in range(augstums):
    for x in range(platums):
        if rezgis[y][x] == "#":
            izmeri.append(aizpildit(x, y))

izmeri.sort(reverse=True)
print("Traipi:", len(izmeri))
print("Izmēri:",
      " ".join(str(s) for s in izmeri))
print("Lielākais:", izmeri[0])
