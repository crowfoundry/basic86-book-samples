class Dalibnieks:
    def __init__(self, vards):
        self.vards = vards
        self.punkti = 0

pija = Dalibnieks("Pija")
edgars = Dalibnieks("Edgars")
edgars.punkti = 15
print(pija.vards, pija.punkti)
print(edgars.vards, edgars.punkti)
