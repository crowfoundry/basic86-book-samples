class Membro:
    def __init__(self, nome):
        self.nome = nome
        self.risolte = []

    def risolvi(self, punti):
        self.risolte.append(punti)

    def totale(self):
        return sum(self.risolte)

edgar = Membro("Edgar")
edgar.risolvi(10)
edgar.risolvi(15)
print(edgar.nome, edgar.totale(), "punti")
