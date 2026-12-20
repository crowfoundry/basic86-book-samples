# DÉFI: Le budget biscuits
# POINTS: 10
# LIVRE: 15
# BUT: Option a 20 biscuits et en mange 3 par jour. Affiche ce qui reste
# après chaque journée entière tant qu'il y en a assez, puis la ligne du
# week-end.
# ATTENDU:
# Jour 1 : reste 17
# Jour 2 : reste 14
# Jour 3 : reste 11
# Jour 4 : reste 8
# Jour 5 : reste 5
# Jour 6 : reste 2
# Il en reste 2 pour le week-end
# FIN
# Les biscuits d'Option
biscuits = 20
par_jour = 3
jour = 0
# À FAIRE : répète tant qu'il y a assez de biscuits.
biscuits = biscuits - par_jour
jour = jour + 1
print(f"Jour {jour} : reste {biscuits}")
