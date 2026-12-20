# L'éditeur de lutins, avec huit vraies
# rangées. [[0] * 8] * 8 serait une seule
# rangée avec huit étiquettes.
grille = [[0] * 8 for rangee in range(8)]

for i in range(8):
    grille[i][i] = 1  # peindre la diagonale

peints = 0
for rangee in grille:
    ligne = ""
    for pixel in rangee:
        if pixel == 1:
            ligne += "#"
            peints += 1
        else:
            ligne += "."
    print(ligne)
print("Peints :", peints)

# copier chaque rangée, pas seulement la
# liste de dehors
copie = [r[:] for r in grille]
copie[0][1] = 1  # on ne peint que la copie
print("La copie a ses propres rangées :",
      grille[0][1] == 0)
