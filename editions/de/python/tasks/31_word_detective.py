# AUFGABE: Der Wortdetektiv
# PUNKTE: 10
# BUCH: 24
# ZIEL: Gib für den Satz aus dem Startprogramm aus: die Zahl der Wörter, das
# längste Wort, die Wörter, die rückwärts gleich gelesen werden (länger
# als ein Buchstabe), und die Zahl der Vokale.
# ERWARTET:
# Wörter: 11
# Längstes: strickt
# Rückwärts gleich: nun stets neben
# Vokale: 17
# ENDE
# Wortdetektiv
satz = ("Pia strickt nun stets am Fenster "
        + "und Option liegt neben ihr")
woerter = satz.split()
print("Wörter:", len(woerter))
# TODO: das längste Wort, die Wörter, die in beide
# Richtungen gleich sind, und die Vokale.
