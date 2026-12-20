class Medlem:
    def __init__(self, namn):
        self.namn = namn
        self.losta = []

    def totalt():
        return sum(self.losta)

pia = Medlem("Pia")
print(pia.totalt())
