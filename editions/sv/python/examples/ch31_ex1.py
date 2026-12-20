class Medlem:
    def __init__(self, namn):
        self.namn = namn
        self.poang = 0

pia = Medlem("Pia")
edgar = Medlem("Edgar")
edgar.poang = 15
print(pia.namn, pia.poang)
print(edgar.namn, edgar.poang)
