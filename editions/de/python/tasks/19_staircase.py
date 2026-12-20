# AUFGABE: Die kaputte Treppe
# PUNKTE: 10
# BUCH: 16
# ZIEL: Steig die Stufen 1 bis 20 auf einer Zeile hinauf. Stufe 13 ist kaputt:
# überspring sie. Auf Stufe 17 schläft Option: Hör dort auf und sag es.
# ERWARTET:
# 1 2 3 4 5 6 7 8 9 10 11 12 14 15 16
# Option schläft auf Stufe 17.
# ENDE
# Die kaputte Treppe
for schritt in range(1, 21):
    # TODO: Stufe 13 überspringen, bei 17 aufhören.
    print(schritt, end=" ")
