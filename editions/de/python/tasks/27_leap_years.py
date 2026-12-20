# AUFGABE: Schaltjahre
# PUNKTE: 15
# BUCH: 21
# ZIEL: Schreib ist_schaltjahr(jahr): durch 4 teilbar, aber nicht durch 100,
# oder durch 400 teilbar. Gib alle Schaltjahre von 1984 bis 2028 auf
# einer Zeile aus, dann wie viele es sind.
# ERWARTET:
# 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028
# 12 Schaltjahre
# ENDE
# Schaltjahre
def ist_schaltjahr(jahr):
    # TODO: die ganze Regel, nicht nur die Hälfte.
    return jahr % 4 == 0


anzahl = 0
for jahr in range(1984, 2029):
    if ist_schaltjahr(jahr):
        print(jahr, end=" ")
        # TODO: Zähl die Schaltjahre auch.
print()
print(anzahl, "Schaltjahre")
