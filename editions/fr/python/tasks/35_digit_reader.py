# DÉFI: Le lecteur de chiffres
# POINTS: 20
# LIVRE: 27
# BUT: Le lecteur de la bibliothèque a trois chiffres d'étagère barbouillés
# (dans le programme de départ, sous forme de listes de textes de 8 sur
# 8). Compare chacun aux modèles propres du ZM-801, de
# zm801.image("digit0") à "digit9" : compte les pixels qui diffèrent, et
# le modèle qui a le moins de différences est la réponse. Affiche la
# réponse et le compte pour chacun, puis le numéro de l'étagère. Dessine
# la dernière tache (en blanc) et son meilleur modèle (en vert) côte à
# côte, 6 pixels par case, en (24, 26) et en (88, 26).
# ATTENDU:
# Tache 1 : un 3 (2 pixels différents)
# Tache 2 : un 7 (4 pixels différents)
# Tache 3 : un 8 (5 pixels différents)
# Étagère 378
# FIN
# Le lecteur de chiffres
import zm801

taches = [
    ["...###..", ".##..##.", ".....##.",
     "...###..", ".....##.", ".##..##.",
     "..####..", "......#."],
    ["..#####.", ".....##.", "....##..",
     "#..##...", "..##....", "..##....",
     "..#.....", "..#....."],
    ["..####..", "###..##.", ".##..##.",
     "...###..", ".##..##.", ".##..#..",
     "..####.#", ".#......"],
]


def differences(a, b):
    """Combien de pixels diffèrent."""
    # À FAIRE : compare les images pixel par pixel.
    return 0


for rangee in zm801.image("digit3"):
    print(rangee)
# À FAIRE : pour chaque tache, trouve le modèle qui a le moins
# de différences ; affiche-le, puis le numéro de l'étagère ;
# dessine la dernière tache et son modèle.
