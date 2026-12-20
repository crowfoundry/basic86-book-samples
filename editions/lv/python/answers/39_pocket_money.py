# Edgara kabatas naudas konts.
class Konts:
    def __init__(self, ipasnieks, atlikums=0):
        self.ipasnieks = ipasnieks
        self.atlikums = atlikums  # centos

    def iemaksat(self, centi):
        self.atlikums += centi

    def teret(self, centi):
        if centi > self.atlikums:
            print(f"Nepietiek: {centi} c")
            return
        self.atlikums -= centi

    def __str__(self):
        return (f"{self.ipasnieks}: "
                + f"{self.atlikums} c")


konts = Konts("Edgars", 500)
print(konts)
konts.teret(120)
print(konts)
konts.teret(400)
print(konts)
konts.iemaksat(250)
print(konts)
