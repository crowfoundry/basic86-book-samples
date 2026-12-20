# DÉFI: L'échiquier
# POINTS: 10
# LIVRE: 19
# BUT: Dessine un échiquier de 8 sur 8 avec des cases de 10 pixels qui
# commence en (40, 10), blanches là où (rangee + colonne) % 2 == 0 et
# noires sinon, avec un cadre orange autour. Affiche combien de cases
# blanches tu as dessinées.
# ATTENDU:
# Cases blanches : 32
# FIN
# Un échiquier
import zm801

zm801.screen()
blanches = 0
for rangee in range(8):
    # À FAIRE : une boucle pour les colonnes, et une case
    # blanche là où (rangee + colonne) % 2 == 0.
    zm801.rect(40, 10 + rangee * 10, 10, 10, 15, fill=True)
zm801.rect(39, 9, 82, 82, 6)
print("Cases blanches :", blanches)
