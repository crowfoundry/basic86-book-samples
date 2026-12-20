# UPPGIFT: Spegla figuren
# POÄNG: 15
# BOK: 27
# MÅL: Skriv ut Edgars R i ett rutnät på 5 × 5, sedan spegelbilden och till
# sist det ursprungliga R:et vridet ett kvarts varv medurs. Lämna en tom
# rad mellan bilderna. Rita det vridna R:et på skärmen från (60, 30).
# Varje # blir en vit kvadrat på 8 × 8 pixlar.
# FÖRVÄNTAT:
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
# SLUT
# Edgars bokstav R
import zm801

figur = ["####.",
         "#...#",
         "####.",
         "#..#.",
         "#...#"]

for rad in figur:
    print(rad)
print()
# TODO: spegelbilden, en tom rad, den vridna
# figuren, och den vridna figuren på skärmen.
