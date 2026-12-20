# UPPGIFT: Labyrintlöparen
# POÄNG: 20
# BOK: 37
# MÅL: Hitta vägen från dörren S till Option B med en rekursiv los(x, y) som
# provar höger, ner, vänster, upp, märker vägen med * och tar bort
# märket vid återvändsgränder. Skriv ut den lösta labyrinten och stegen,
# och rita den: väggar vita, väg och dörr orange, Option grön, rutor på
# 10 pixlar från (35, 15).
# FÖRVÄNTAT:
# #########
# #S**#***#
# #.#*#*#*#
# #.#***#*#
# #.#####*#
# #...#..B#
# #########
# Steg: 14
# SLUT
# Labyrintlöparen
import zm801

plan = ["#########",
        "#S..#...#",
        "#.#.#.#.#",
        "#.#...#.#",
        "#.#####.#",
        "#...#..B#",
        "#########"]
labyrint = [list(rad) for rad in plan]


def los(x, y):
    """True om B kan nås från (x, y)."""
    # TODO: True på B, False på en vägg eller en
    # märkt ruta; märk, prova höger, ner, vänster,
    # upp; om inget fungerar, ta bort märket och
    # returnera False.
    return False


labyrint[1][1] = "."  # dörren är golv medan vi letar
los(1, 1)
labyrint[1][1] = "S"
for rad in labyrint:
    print("".join(rad))
