# DÉFI: Le lutin dans le miroir
# POINTS: 15
# LIVRE: 27
# BUT: Affiche le lutin drapeau de 5 sur 5 d'Edgar, puis son image dans le
# miroir, puis le lutin tourné d'un quart de tour dans le sens des
# aiguilles d'une montre, avec une ligne vide entre eux. Dessine aussi
# le lutin tourné sur l'écran : des carrés blancs de 8 sur 8 pour les #,
# coin en haut à gauche en (60, 30).
# ATTENDU:
# #####
# ####.
# #####
# #....
# #....
#
# #####
# .####
# #####
# ....#
# ....#
#
# #####
# ..###
# ..###
# ..###
# ..#.#
# FIN
# Le lutin drapeau d'Edgar
import zm801

lutin = ["#####",
         "####.",
         "#####",
         "#....",
         "#...."]

for rangee in lutin:
    print(rangee)
print()
# À FAIRE : l'image dans le miroir, une ligne vide, le
# lutin tourné, et le lutin tourné sur l'écran.
