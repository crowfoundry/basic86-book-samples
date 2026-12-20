# L'étiquette d'Option : chaque valeur et sa
# sorte.
nom = "Option"
age = 4
poids = 7.5
gentil_chien = True

print("Nom :", nom,
      "(" + type(nom).__name__ + ")")
print("Âge :", age,
      "(" + type(age).__name__ + ")")
print("Poids :", poids,
      "(" + type(poids).__name__ + ")")
print("Gentil chien :", gentil_chien,
      "(" + type(gentil_chien).__name__ + ")")

# tapé comme du texte : d'abord un nombre
age_texte = "4"
print("Âge l'an prochain :",
      int(age_texte) + 1)
