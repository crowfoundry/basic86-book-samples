class Medlem:
    def __init__(self, namn):
        self.namn = namn
        self.losta = []

    def los(self, poang):
        self.losta.append(poang)

    def totalt(self):
        return sum(self.losta)

edgar = Medlem("Edgar")
edgar.los(10)
edgar.los(15)
print(edgar.namn, edgar.totalt(), "poäng")
