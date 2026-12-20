class Membre:
    def __init__(self, nom):
        self.nom = nom
        self.points = 0

pia = Membre("Pia")
edgar = Membre("Edgar")
edgar.points = 15
print(pia.nom, pia.points)
print(edgar.nom, edgar.points)
