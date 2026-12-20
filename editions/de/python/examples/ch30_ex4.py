def zaehler_bauen():
    anzahl = 0
    def naechste_zahl():
        nonlocal anzahl
        anzahl += 1
        return anzahl
    return naechste_zahl

schminken = zaehler_bauen()
spiel = zaehler_bauen()
print(schminken(), schminken())
print(spiel(), schminken())
