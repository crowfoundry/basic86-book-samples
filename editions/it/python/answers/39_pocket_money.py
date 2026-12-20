# Il conto della paghetta di Edgar.
class Conto:
    def __init__(self, titolare, saldo=0):
        self.titolare = titolare
        self.saldo = saldo  # in centesimi

    def deposita(self, centesimi):
        self.saldo += centesimi

    def spendi(self, centesimi):
        if centesimi > self.saldo:
            print("Non basta per", centesimi,
                  "cent")
            return
        self.saldo -= centesimi

    def __str__(self):
        return (f"{self.titolare}: "
                + f"{self.saldo} cent")


conto = Conto("Edgar", 500)
print(conto)
conto.spendi(120)
print(conto)
conto.spendi(400)
print(conto)
conto.deposita(250)
print(conto)
