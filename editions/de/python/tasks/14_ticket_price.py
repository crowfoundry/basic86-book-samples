# AUFGABE: Eintrittspreise
# PUNKTE: 10
# BUCH: 14
# ZIEL: Lies ein Alter und gib die Museumskarte aus: unter 7 frei, 7 bis 15
# Kind 150 c, 16 bis 64 Erwachsener 300 c, ab 65 Senior 150 c. TESTEN
# nimmt die Grenze 16.
# EINGABE:
# 16
# ENDE
# ERWARTET:
# Alter 16: Erwachsener, 300 c
# ENDE
# Museumskarten
alter = int(input())

if alter < 7:
    art = "frei"
    preis = 0
else:
    art = "Kind"
    preis = 150
# TODO: Füg die Wege für Erwachsene und Senioren
# mit elif hinzu.

print(f"Alter {alter}: {art}, {preis} c")
