grille = [[0] * 8] * 8
grille[2][5] = 1
for rangee in grille:
    print("".join(str(p) for p in rangee))
