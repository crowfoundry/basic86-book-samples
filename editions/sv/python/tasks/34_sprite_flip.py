# UPPGIFT: Spegla figuren
# POÄNG: 15
# BOK: 27
# MÅL: Skriv ut Edgars flagga på 5 gånger 5, sedan dess spegelbild, sedan
# figuren vriden ett kvarts varv medurs, med en tom rad emellan. Rita
# den vridna figuren på skärmen också: vita rutor på 8 gånger 8 för #,
# med övre vänstra hörnet vid (60, 30).
# FÖRVÄNTAT:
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
# SLUT
# Edgars flaggfigur
import zm801

figur = ["#####",
         "####.",
         "#####",
         "#....",
         "#...."]

for rad in figur:
    print(rad)
print()
# TODO: spegelbilden, en tom rad, den vridna
# figuren, och den vridna figuren på skärmen.
