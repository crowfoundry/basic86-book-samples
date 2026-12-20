# AUFGABE: Die Strickschrift
# PUNKTE: 15
# BUCH: 17
# ZIEL: Gib Pias 9-mal-9-Rautenmuster in einem Rahmen aus. Ein Feld ist #,
# wenn sein Abstand vom Mittelfeld (Reihen plus Spalten) genau 4 ist
# oder wenn es das Mittelfeld selbst ist; sonst ist es ein Punkt.
# ERWARTET:
# +---------+
# |....#....|
# |...#.#...|
# |..#...#..|
# |.#.....#.|
# |#...#...#|
# |.#.....#.|
# |..#...#..|
# |...#.#...|
# |....#....|
# +---------+
# ENDE
# Pias Rautenmuster
print("+" + "-" * 9 + "+")
for reihe in range(9):
    zeile = "|"
    for spalte in range(9):
        # TODO: # oder . für dieses Feld.
        zeile = zeile + "."
    print(zeile + "|")
print("+" + "-" * 9 + "+")
