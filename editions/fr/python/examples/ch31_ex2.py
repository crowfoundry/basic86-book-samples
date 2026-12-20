class Membre:
    def __init__(self, nom):
        self.nom = nom
        self.resolus = []

    def resoudre(self, points):
        self.resolus.append(points)

    def total(self):
        return sum(self.resolus)

edgar = Membre("Edgar")
edgar.resoudre(10)
edgar.resoudre(15)
print(edgar.nom, edgar.total(), "points")
