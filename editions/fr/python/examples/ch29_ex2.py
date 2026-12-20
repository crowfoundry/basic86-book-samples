grille = [[0] * 8 for _ in range(8)]
grille[2][5] = 1
print(grille[0] is grille[7])
print([rangee[5] for rangee in grille])
