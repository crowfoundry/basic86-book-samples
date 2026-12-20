# DÉFI: Le compte d'argent de poche
# POINTS: 10
# LIVRE: 31
# BUT: Écris une classe Compte avec un propriétaire et un solde en centimes,
# deposer(centimes), depenser(centimes) qui refuse quand il n'y a pas
# assez, et __str__. Fais tourner la semaine du programme de départ.
# ATTENDU:
# Edgar : 500 c
# Edgar : 380 c
# Refusé : 400 c
# Edgar : 380 c
# Edgar : 630 c
# FIN
# Le compte d'argent de poche d'Edgar
class Compte:
    def __init__(self, proprietaire, solde=0):
        self.proprietaire = proprietaire
        self.solde = solde

    # À FAIRE : deposer, depenser (qui refuse quand il n'y
    # a pas assez), et __str__.


compte = Compte("Edgar", 500)
print(compte)
compte.depenser(120)
print(compte)
compte.depenser(400)
print(compte)
compte.deposer(250)
print(compte)
