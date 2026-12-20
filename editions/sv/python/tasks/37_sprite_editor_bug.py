# UPPGIFT: Buggen i figurritaren
# POÄNG: 15
# BOK: 29
# MÅL: Edgars ritprogram gör ett tomt rutnät på 8 gånger 8 med [[0] * 8] * 8
# och målar diagonalen, men hela bilden fylls. Gör rutnätet med separata
# rader, måla diagonalen, skriv ut det med # och ., räkna de målade
# pixlarna, och visa kopieringstestet.
# FÖRVÄNTAT:
# #.......
# .#......
# ..#.....
# ...#....
# ....#...
# .....#..
# ......#.
# .......#
# Målade: 8
# Kopian har egna rader: True
# SLUT
# Edgars figurritare
rutnat = [[0] * 8] * 8

for i in range(8):
    rutnat[i][i] = 1  # måla diagonalen

malade = 0
for rad in rutnat:
    textrad = ""
    for pixel in rad:
        if pixel == 1:
            textrad += "#"
            malade += 1
        else:
            textrad += "."
    print(textrad)
print("Målade:", malade)
# TODO: kopiera rutnätet rad för rad, måla
# kopian på rad 0, kolumn 1, och skriv ut
# kopieringstestet.
