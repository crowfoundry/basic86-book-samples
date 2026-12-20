def zaehler_bauen():
    anzahl = 0
    def naechste_zahl():
        anzahl = anzahl + 1
        return anzahl
    return naechste_zahl

automat = zaehler_bauen()
print(automat())
