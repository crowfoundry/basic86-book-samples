# DÉFI: Le bug de l'éditeur de lutins
# POINTS: 15
# LIVRE: 29
# BUT: L'éditeur d'Edgar fabrique une grille vide de 8 sur 8 avec [[0] * 8] *
# 8 et peint la diagonale, mais tout le dessin se remplit. Fabrique la
# grille avec des rangées séparées, peins la diagonale, affiche-la avec
# des # et des ., compte les pixels peints, et montre le test de la
# copie.
# ATTENDU:
# #.......
# .#......
# ..#.....
# ...#....
# ....#...
# .....#..
# ......#.
# .......#
# Peints : 8
# La copie a ses propres rangées : True
# FIN
# L'éditeur de lutins d'Edgar
grille = [[0] * 8] * 8

for i in range(8):
    grille[i][i] = 1  # peindre la diagonale

peints = 0
for rangee in grille:
    ligne = ""
    for pixel in rangee:
        if pixel == 1:
            ligne += "#"
            peints += 1
        else:
            ligne += "."
    print(ligne)
print("Peints :", peints)
# À FAIRE : copie la grille rangée par rangée, peins la copie
# à la rangée 0, colonne 1, et affiche le test de la copie.
