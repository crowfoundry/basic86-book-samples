texte = "La salle 14 ouvre vers 4 h"
voyelles = 0
chiffres = ""
for c in texte.lower():
    if c in "aeiou":
        voyelles += 1
    elif c.isdigit():
        chiffres = chiffres + c
print("Voyelles :", voyelles,
      "chiffres :", chiffres)
print("Salle".isalpha(), "14".isdigit())
