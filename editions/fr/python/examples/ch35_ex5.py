page = ["##.....#....",
        "##....###...",
        ".......#..#.",
        "..........##",
        ".##.....###.",
        "..#........."]
grille = [list(r) for r in page]

def remplir(x, y, marque):
    if y < 0 or y >= len(grille):
        return 0
    if x < 0 or x >= len(grille[y]):
        return 0
    if grille[y][x] != "#":
        return 0
    grille[y][x] = marque
    return (1 + remplir(x + 1, y, marque)
              + remplir(x - 1, y, marque)
              + remplir(x, y + 1, marque)
              + remplir(x, y - 1, marque))

lettres = "ABCDEFGHIJ"
tailles = []
for y in range(len(grille)):
    for x in range(len(grille[y])):
        if grille[y][x] == "#":
            marque = lettres[len(tailles)]
            taille = remplir(x, y, marque)
            tailles.append(taille)
for r in grille:
    print("".join(r))
print("Taches :", len(tailles),
      "tailles :", tailles)
