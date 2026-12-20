# DÉFI: Chacun son tour
# POINTS: 15
# LIVRE: 34
# BUT: Pia a trois rangs à tricoter, Edgar deux pixels à dessiner et Lina
# veut dire quatre fois « Encore ! ». Donne un tour à chaque générateur
# et affiche ce qu’il fait. Quand il signale StopIteration, retire-le de
# la file. Combien de tours ont-ils pris en tout ?
# ATTENDU:
# Pia tricote le rang 1
# Edgar dessine le pixel 1
# Lina dit encore 1
# Pia tricote le rang 2
# Edgar dessine le pixel 2
# Lina dit encore 2
# Pia tricote le rang 3
# Lina dit encore 3
# Lina dit encore 4
# Tout est fini après 9 tours
# FIN
# Trois travaux, chacun son tour
def tricoter(rangs):
    for rang in range(1, rangs + 1):
        yield f"Pia tricote le rang {rang}"


# À FAIRE : dessiner(pixels) et encore(fois), comme tricoter.

file = [tricoter(3)]
tours = 0
# À FAIRE : prends le premier travail, donne-lui un tour avec
# next(), et remets-le au bout de la file, sauf s'il a
# fini (StopIteration).
print(f"Tout est fini après {tours} tours")
