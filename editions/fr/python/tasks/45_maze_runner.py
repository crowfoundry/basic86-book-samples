# DÉFI: Le coureur du labyrinthe
# POINTS: 20
# LIVRE: 37
# BUT: Trouve le chemin de la porte S jusqu'à Option B avec une fonction
# récursive resoudre(x, y) qui essaie à droite, en bas, à gauche, en
# haut, marque le chemin avec des *, et efface les marques des
# culs-de-sac. Affiche le labyrinthe résolu et le nombre de pas, et
# dessine-le : murs en blanc, chemin et porte en orange, Option en vert,
# des cases de 10 pixels à partir de (35, 15).
# ATTENDU:
# #########
# #S**#***#
# #.#*#*#*#
# #.#***#*#
# #.#####*#
# #...#..B#
# #########
# Pas : 14
# FIN
# Le coureur du labyrinthe
import zm801

plan = ["#########",
        "#S..#...#",
        "#.#.#.#.#",
        "#.#...#.#",
        "#.#####.#",
        "#...#..B#",
        "#########"]
labyrinthe = [list(r) for r in plan]


def resoudre(x, y):
    """True si on peut atteindre B depuis (x, y)."""
    # À FAIRE : True sur B, False sur un mur ou une case
    # marquée ; marque, essaie droite, bas, gauche, haut ; si
    # rien ne marche, efface la marque et rends False.
    return False


labyrinthe[1][1] = "."  # la porte est du sol pendant la recherche
resoudre(1, 1)
labyrinthe[1][1] = "S"
for rangee in labyrinthe:
    print("".join(rangee))
