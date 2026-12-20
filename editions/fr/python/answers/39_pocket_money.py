# Le compte d'argent de poche d'Edgar.
class Compte:
    def __init__(self, proprietaire, solde=0):
        self.proprietaire = proprietaire
        self.solde = solde  # en centimes

    def deposer(self, centimes):
        self.solde += centimes

    def depenser(self, centimes):
        if centimes > self.solde:
            print("Refusé :", centimes, "c")
            return
        self.solde -= centimes

    def __str__(self):
        return (f"{self.proprietaire} : "
                + f"{self.solde} c")


compte = Compte("Edgar", 500)
print(compte)
compte.depenser(120)
print(compte)
compte.depenser(400)
print(compte)
compte.deposer(250)
print(compte)
