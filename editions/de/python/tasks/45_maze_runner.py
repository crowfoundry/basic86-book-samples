# AUFGABE: Der Labyrinthläufer
# PUNKTE: 20
# BUCH: 37
# ZIEL: Finde den Weg von der Tür S zu Option B mit einem rekursiven loesen(x,
# y), das rechts, unten, links, oben probiert, den Weg mit * markiert
# und Sackgassen wieder freigibt. Gib das gelöste Labyrinth und die
# Schritte aus und zeichne es: Wände weiß, Weg und Tür orange, Option
# grün, Felder von 10 Pixeln ab (35, 15).
# ERWARTET:
# #########
# #S**#***#
# #.#*#*#*#
# #.#***#*#
# #.#####*#
# #...#..B#
# #########
# Schritte: 14
# ENDE
# Der Labyrinthläufer
import zm801

plan = ["#########",
        "#S..#...#",
        "#.#.#.#.#",
        "#.#...#.#",
        "#.#####.#",
        "#...#..B#",
        "#########"]
labyrinth = [list(reihe) for reihe in plan]


def loesen(x, y):
    """True, wenn B von (x, y) aus geht."""
    # TODO: True auf B, False auf einer Wand oder
    # einem markierten Feld; markieren, rechts,
    # unten, links, oben probieren; wenn nichts
    # klappt, Markierung weg und False.
    return False


# die Tür ist Boden, solange wir suchen
labyrinth[1][1] = "."
loesen(1, 1)
labyrinth[1][1] = "S"
for reihe in labyrinth:
    print("".join(reihe))
