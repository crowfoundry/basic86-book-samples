# AUFGABE: Der Primzahlfinder
# PUNKTE: 15
# BUCH: 21
# ZIEL: Schreib ist_primzahl(n), die Teiler ab 2 ausprobiert, solange d * d <=
# n ist, und gib die Primzahlen von 1 bis 50 auf einer Zeile aus, dann
# wie viele es sind.
# ERWARTET:
# 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
# 15 Primzahlen
# ENDE
# Die Primzahlen von 1 bis 50
def ist_primzahl(n):
    # TODO: Probier die Teiler ab 2, solange
    # d * d <= n ist.
    return n % 2 == 1


anzahl = 0
for n in range(1, 51):
    if ist_primzahl(n):
        print(n, end=" ")
        anzahl = anzahl + 1
print()
print(anzahl, "Primzahlen")
