# AUFGABE: Die Figur spiegeln
# PUNKTE: 15
# BUCH: 27
# ZIEL: Gib Edgars R im 5 × 5-Raster aus, dann sein Spiegelbild und
# schließlich das ursprüngliche R um 90° im Uhrzeigersinn gedreht. Lass
# eine Leerzeile zwischen den Bildern. Zeichne das gedrehte R ab (60,
# 30) auf den Bildschirm. Jedes # ist ein weißes Quadrat von 8 × 8
# Pixeln.
# ERWARTET:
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
# ENDE
# Edgars Buchstabe R
import zm801

figur = ["####.",
         "#...#",
         "####.",
         "#..#.",
         "#...#"]

for reihe in figur:
    print(reihe)
print()
# TODO: das Spiegelbild, eine Leerzeile, die
# gedrehte Figur und die gedrehte Figur auf dem
# Bildschirm.
