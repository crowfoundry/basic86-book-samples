# DÉFI: La machine à étiquettes
# POINTS: 10
# LIVRE: 8
# BUT: Fabrique l'étiquette d'Option : chaque valeur avec le nom de sa sorte.
# Puis transforme l'âge, tapé comme du texte, en nombre, et ajoutes-y
# un.
# ATTENDU:
# Nom : Option (str)
# Âge : 4 (int)
# Poids : 7.5 (float)
# Gentil chien : True (bool)
# Âge l'an prochain : 5
# FIN
# L'étiquette d'Option
nom = "Option"
age = 4
poids = 7.5
gentil_chien = True

print("Nom :", nom, "(" + type(nom).__name__ + ")")
# À FAIRE : la même chose pour age, poids et gentil_chien.

age_texte = "4"
# À FAIRE : cette ligne s'arrête avec une TypeError. Corrige-la.
print("Âge l'an prochain :", age_texte + 1)
