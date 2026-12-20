# DÉFI: Le compteur de taches
# POINTS: 20
# LIVRE: 35
# BUT: La page scannée de Madame Parclé a des taches d'encre. Compte les
# taches (des groupes de # qui se touchent en haut, en bas, à gauche ou
# à droite) avec un remplissage récursif, et affiche combien il y en a,
# leurs tailles de la plus grande à la plus petite, et la plus grande.
# ATTENDU:
# Taches : 6
# Tailles : 5 5 4 4 2 1
# La plus grande : 5
# FIN
# Compter les taches d'encre
page = ["##......#...",
        "##.....###..",
        "........#...",
        "..#.........",
        ".###....##..",
        "..#.....##..",
        "............",
        "#.........##"]

grille = [list(r) for r in page]
hauteur = len(grille)
largeur = len(grille[0])


def remplir(x, y):
    """Marque une tache, rend sa taille."""
    # À FAIRE : 0 hors de la page ou si la case
    # n'est pas un "#". Sinon, marque-la et ajoute
    # les quatre voisines.
    return 1


tailles = []
for y in range(hauteur):
    for x in range(largeur):
        if grille[y][x] == "#":
            tailles.append(remplir(x, y))
print("Taches :", len(tailles))
