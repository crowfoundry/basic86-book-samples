# Pias 9 x 9 Rautenmuster im Rahmen.
print("+" + "-" * 9 + "+")
for reihe in range(9):
    zeile = "|"
    for spalte in range(9):
        # Schritte vom Mittelfeld (4, 4)
        weit = abs(reihe - 4) + abs(spalte - 4)
        if weit == 4 or weit == 0:
            zeile = zeile + "#"
        else:
            zeile = zeile + "."
    print(zeile + "|")
print("+" + "-" * 9 + "+")
