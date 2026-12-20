# Deux listes, pas deux étiquettes sur une
# seule liste.
liste_pia = ["laine", "aiguilles"]
# .copy() fabrique une nouvelle liste :
# celle d'Edgar
liste_edgar = liste_pia.copy()
liste_edgar.append("papier quadrillé")

print("Pia :", ", ".join(liste_pia))
print("Edgar :", ", ".join(liste_edgar))
print("Même liste ?", liste_edgar is liste_pia)
