# AUFGABE: Das Taschengeldkonto
# PUNKTE: 10
# BUCH: 31
# ZIEL: Schreib eine Klasse Konto mit einem Besitzer und einem Kontostand in
# Cent, einzahlen(cent), ausgeben(cent), das sich weigert, wenn nicht
# genug da ist, und __str__. Lass die Woche aus dem Startprogramm
# laufen.
# ERWARTET:
# Edgar: 500 c
# Edgar: 380 c
# Zu wenig für 400 c
# Edgar: 380 c
# Edgar: 630 c
# ENDE
# Edgars Taschengeldkonto
class Konto:
    def __init__(self, besitzer, kontostand=0):
        self.besitzer = besitzer
        self.kontostand = kontostand

    # TODO: einzahlen, ausgeben (weigert sich, wenn
    # nicht genug da ist) und __str__.


konto = Konto("Edgar", 500)
print(konto)
konto.ausgeben(120)
print(konto)
konto.ausgeben(400)
print(konto)
konto.einzahlen(250)
print(konto)
