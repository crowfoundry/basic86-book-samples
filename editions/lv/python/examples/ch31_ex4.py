class Suns:
    kajas = 4

    def __init__(self, vards, klat):
        self.vards = vards
        self.klat = klat

    def ir_klat(self):
        return self.klat

    def sveicinat(self):
        if self.ir_klat():
            return self.vards + " ir klāt!"
        return None

opcija = Suns("Opcija", False)
print(opcija.kajas, "kājas:",
      opcija.sveicinat())
opcija.klat = True
print(opcija.sveicinat())
