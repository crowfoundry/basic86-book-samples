# DÉFI: Le lutin dans le miroir
# POINTS: 15
# LIVRE: 27
# BUT: Affiche le R d’Edgar sur une grille de 5 × 5, puis son reflet et enfin
# le R de départ tourné d’un quart de tour dans le sens des aiguilles
# d’une montre. Laisse une ligne vide entre les dessins. Trace le R
# tourné à l’écran à partir de (60, 30). Chaque # devient un carré blanc
# de 8 × 8 pixels.
# ATTENDU:
# ####.
# #...#
# ####.
# #..#.
# #...#
#
# .####
# #...#
# .####
# .#..#
# #...#
#
# #####
# ..#.#
# ..#.#
# .##.#
# #..#.
# FIN
# La lettre R d’Edgar
import zm801

lutin = ["####.",
         "#...#",
         "####.",
         "#..#.",
         "#...#"]

for rangee in lutin:
    print(rangee)
print()
# À FAIRE : l'image dans le miroir, une ligne vide, le
# lutin tourné, et le lutin tourné sur l'écran.
