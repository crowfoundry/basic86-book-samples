affiche = "club le jeudi à seize heures"
mots = affiche.split()
print(mots, len(mots))
print("-".join(mots))
print(affiche.replace("seize", "dix-sept"))
print(affiche.count("e"), affiche.find("jeu"))
print(affiche.startswith("club"))
