class Dalibnieks:
    def __init__(self, vards):
        self.vards = vards
        self.atrisinati = []

    def atrisinat(self, punkti):
        self.atrisinati.append(punkti)

    def kopsumma(self):
        return sum(self.atrisinati)

edgars = Dalibnieks("Edgars")
edgars.atrisinat(10)
edgars.atrisinat(15)
print(edgars.vards, edgars.kopsumma(),
      "punkti")
