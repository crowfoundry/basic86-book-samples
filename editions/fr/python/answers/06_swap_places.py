# Changer de place, à la façon de Python.
gauche = "Pia"
droite = "Edgar"
print("Avant :", gauche, "|", droite)
# les deux valeurs de droite sont lues
# d'abord, puis les deux étiquettes bougent
gauche, droite = droite, gauche
print("Après :", gauche, "|", droite)

premier = "Lina"
deuxieme = "Benny"
troisieme = "Option"
print("Places :", premier + ",",
      deuxieme + ",", troisieme)
# la même idée avec trois noms
premier, deuxieme, troisieme = (
    deuxieme, troisieme, premier)
print("Tour :", premier + ",",
      deuxieme + ",", troisieme)
