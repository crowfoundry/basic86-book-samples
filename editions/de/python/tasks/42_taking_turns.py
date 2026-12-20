# AUFGABE: Abwechselnd
# PUNKTE: 15
# BUCH: 34
# ZIEL: Pia strickt drei Reihen, Edgar zeichnet zwei Pixel und Lina möchte
# viermal „Noch mal!“ sagen. Lass jeden Generator der Reihe nach einen
# Schritt machen und gib aus, was passiert. Meldet ein Generator
# StopIteration, nimm ihn aus der Reihe. Wie viele Schritte waren es
# insgesamt?
# ERWARTET:
# Pia strickt Reihe 1
# Edgar malt Pixel 1
# Lina sagt nochmal 1
# Pia strickt Reihe 2
# Edgar malt Pixel 2
# Lina sagt nochmal 2
# Pia strickt Reihe 3
# Lina sagt nochmal 3
# Lina sagt nochmal 4
# Alles fertig nach 9 Zügen
# ENDE
# Drei Aufgaben wechseln sich ab
def stricken(reihen):
    for reihe in range(1, reihen + 1):
        yield f"Pia strickt Reihe {reihe}"


# TODO: zeichnen(pixel) und nochmal(mal), wie
# stricken.

warteschlange = [stricken(3)]
zuege = 0
# TODO: Nimm die erste Aufgabe, gib ihr mit next()
# einen Zug und stell sie wieder hinten an, außer
# sie ist fertig (StopIteration).
print(f"Alles fertig nach {zuege} Zügen")
