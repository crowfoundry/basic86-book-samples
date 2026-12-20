# AUFGABE: Die Quersumme
# PUNKTE: 10
# BUCH: 21
# ZIEL: Schreib quersumme(n), die die Summe der Ziffern von n zurückgibt, mit
# % und // (nicht mit Text). Gib sie für 1986, 2026 und 99999 aus.
# ERWARTET:
# 1986: 24
# 2026: 10
# 99999: 45
# ENDE
# Die Quersumme einer Zahl
def quersumme(n):
    summe = 0
    # TODO: Zähl jede Ziffer dazu, nicht nur die
    # letzte.
    summe = summe + n % 10
    return summe


print("1986:", quersumme(1986))
print("2026:", quersumme(2026))
print("99999:", quersumme(99999))
