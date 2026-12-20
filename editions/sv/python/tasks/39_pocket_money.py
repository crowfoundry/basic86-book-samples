# UPPGIFT: Fickpengakontot
# POÄNG: 10
# BOK: 31
# MÅL: Skriv en klass Konto med en ägare och ett saldo i cent, satt_in(cent),
# spendera(cent) som vägrar när pengarna inte räcker, och __str__. Kör
# veckan från startkoden. I den här uppgiften är startsaldot och alla
# insättningar och köp icke-negativa.
# FÖRVÄNTAT:
# Edgar: 500 c
# Edgar: 380 c
# Räcker inte till 400 c
# Edgar: 380 c
# Edgar: 630 c
# SLUT
# Edgars fickpengakonto
class Konto:
    def __init__(self, agare, saldo=0):
        self.agare = agare
        self.saldo = saldo

    # TODO: satt_in, spendera (som vägrar när
    # pengarna inte räcker), och __str__.


konto = Konto("Edgar", 500)
print(konto)
konto.spendera(120)
print(konto)
konto.spendera(400)
print(konto)
konto.satt_in(250)
print(konto)
