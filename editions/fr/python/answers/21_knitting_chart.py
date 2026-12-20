# La grille en losange de 9 x 9 de Pia, dans
# un cadre.
print("+" + "-" * 9 + "+")
for rangee in range(9):
    ligne = "|"
    for colonne in range(9):
        # pas depuis le centre (4, 4)
        d = abs(rangee - 4) + abs(colonne - 4)
        if d == 4 or d == 0:
            ligne = ligne + "#"
        else:
            ligne = ligne + "."
    print(ligne + "|")
print("+" + "-" * 9 + "+")
