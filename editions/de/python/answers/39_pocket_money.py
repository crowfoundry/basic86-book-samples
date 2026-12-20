# Edgars Taschengeldkonto.
class Konto:
    def __init__(self, besitzer, kontostand=0):
        self.besitzer = besitzer
        self.kontostand = kontostand  # in Cent

    def einzahlen(self, cent):
        self.kontostand += cent

    def ausgeben(self, cent):
        if cent > self.kontostand:
            print(f"Zu wenig für {cent} c")
            return
        self.kontostand -= cent

    def __str__(self):
        return (f"{self.besitzer}: "
                + f"{self.kontostand} c")


konto = Konto("Edgar", 500)
print(konto)
konto.ausgeben(120)
print(konto)
konto.ausgeben(400)
print(konto)
konto.einzahlen(250)
print(konto)
