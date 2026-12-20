# DÉFI: La grille de tricot
# POINTS: 15
# LIVRE: 17
# BUT: Affiche la grille en losange de 9 sur 9 de Pia, dans un cadre. Une
# case vaut # quand sa distance au centre (rangées plus colonnes) vaut
# exactement 4, ou quand c'est le centre lui-même ; sinon, c'est un
# point.
# ATTENDU:
# +---------+
# |....#....|
# |...#.#...|
# |..#...#..|
# |.#.....#.|
# |#...#...#|
# |.#.....#.|
# |..#...#..|
# |...#.#...|
# |....#....|
# +---------+
# FIN
# La grille en losange de Pia
print("+" + "-" * 9 + "+")
for rangee in range(9):
    ligne = "|"
    for colonne in range(9):
        # À FAIRE : # ou . pour cette case.
        ligne = ligne + "."
    print(ligne + "|")
print("+" + "-" * 9 + "+")
