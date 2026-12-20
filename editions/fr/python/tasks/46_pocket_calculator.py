# DÉFI: La calculatrice de poche
# POINTS: 20
# LIVRE: 38
# BUT: Lis des calculs jusqu'à la fin de l'entrée. Découpe chacun en jetons,
# puis calcule-le avec une fonction par règle : expression (+ -), terme
# (* /), facteur (nombre, moins, parenthèses). Signale les erreurs avec
# ta propre ErreurCalcul. Affiche les résultats entiers sans .0.
# ENTRÉE:
# 2 + 3 * 4
# (2 + 3) * 4
# -3 + 10 / 4
# 100 - 7 * (2 + 3) / 5
# 7 / (2 - 2)
# 2 * (3 + 4
# 3 $ 4
# FIN
# ATTENDU:
# 2 + 3 * 4 = 14
# (2 + 3) * 4 = 20
# -3 + 10 / 4 = -0.5
# 100 - 7 * (2 + 3) / 5 = 93
# 7 / (2 - 2) -> Erreur : division par zéro
# 2 * (3 + 4 -> Erreur : il manque )
# 3 $ 4 -> Erreur : '$' inattendu en position 3
# FIN
# Une calculatrice de poche
class ErreurCalcul(Exception):
    pass


def jetons(texte):
    """Nombres et symboles, sans espaces."""
    # À FAIRE : les nombres, + - * / ( ), saute les espaces,
    # et lève ErreurCalcul pour tout le reste.
    return texte.split()


while True:
    try:
        ligne = input()
    except EOFError:
        break
    # À FAIRE : calcule avec expression(), terme() et
    # facteur(), et attrape ErreurCalcul.
    print(ligne, "->", jetons(ligne))
