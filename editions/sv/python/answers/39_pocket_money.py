# Edgars fickpengakonto.
class Konto:
    def __init__(self, agare, saldo=0):
        self.agare = agare
        self.saldo = saldo  # i cent

    def satt_in(self, cent):
        self.saldo += cent

    def spendera(self, cent):
        if cent > self.saldo:
            print(f"Räcker inte till {cent} c")
            return
        self.saldo -= cent

    def __str__(self):
        return (f"{self.agare}: "
                + f"{self.saldo} c")


konto = Konto("Edgar", 500)
print(konto)
konto.spendera(120)
print(konto)
konto.spendera(400)
print(konto)
konto.satt_in(250)
print(konto)
