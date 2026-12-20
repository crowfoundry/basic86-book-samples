# AUFGABE: Die Figur spiegeln
# PUNKTE: 15
# BUCH: 27
# ZIEL: Gib Edgars 5-mal-5-Fahnenfigur aus, dann ihr Spiegelbild, dann die
# Figur um eine Vierteldrehung im Uhrzeigersinn gedreht, mit einer
# Leerzeile dazwischen. Zeichne die gedrehte Figur auch auf den
# Bildschirm: weiße Quadrate von 8 mal 8 für jedes #, links oben bei
# (60, 30).
# ERWARTET:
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
# ENDE
# Edgars Fahnenfigur
import zm801

figur = ["#####",
         "####.",
         "#####",
         "#....",
         "#...."]

for reihe in figur:
    print(reihe)
print()
# TODO: das Spiegelbild, eine Leerzeile, die
# gedrehte Figur und die gedrehte Figur auf dem
# Bildschirm.
