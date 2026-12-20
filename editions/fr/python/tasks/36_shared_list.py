# DÉFI: La liste partagée
# POINTS: 10
# LIVRE: 28
# BUT: Edgar a copié la liste de courses de Pia et y a ajouté du papier
# quadrillé, et maintenant la liste de Pia l'a aussi. Corrige ça avec un
# seul changement pour que chacun ait sa propre liste, et affiche si les
# deux noms désignent la même liste.
# ATTENDU:
# Pia : laine, aiguilles
# Edgar : laine, aiguilles, papier quadrillé
# Même liste ? False
# FIN
# La liste partagée
liste_pia = ["laine", "aiguilles"]
liste_edgar = liste_pia
liste_edgar.append("papier quadrillé")

print("Pia :", ", ".join(liste_pia))
print("Edgar :", ", ".join(liste_edgar))
# À FAIRE : affiche si les deux noms sont sur la même liste.
