class Chien:
    pattes = 4

    def __init__(self, nom, present):
        self.nom = nom
        self.present = present

    def est_present(self):
        return self.present

    def saluer(self):
        if self.est_present():
            return self.nom + " est là !"
        return None

option = Chien("Option", False)
print(option.pattes, "pattes", option.saluer())
option.present = True
print(option.saluer())
