# MISSIONE: Il conto della paghetta
# PUNTI: 10
# LIBRO: 31
# OBIETTIVO: Scrivi una classe Conto con un titolare e un saldo in centesimi,
# deposita(centesimi), spendi(centesimi) che rifiuta quando i soldi non
# bastano, e __str__. Fai girare la settimana del file della missione.
# ATTESO:
# Edgar: 500 cent
# Edgar: 380 cent
# Non basta per 400 cent
# Edgar: 380 cent
# Edgar: 630 cent
# FINE
# Il conto della paghetta di Edgar
class Conto:
    def __init__(self, titolare, saldo=0):
        self.titolare = titolare
        self.saldo = saldo

    # TODO: deposita, spendi (rifiuta quando i soldi
    # non bastano), e __str__.


conto = Conto("Edgar", 500)
print(conto)
conto.spendi(120)
print(conto)
conto.spendi(400)
print(conto)
conto.deposita(250)
print(conto)
