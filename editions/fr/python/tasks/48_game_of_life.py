# DÉFI: Le jeu de la vie
# POINTS: 20
# LIVRE: 40
# BUT: Sur une grille de 40 sur 25 cellules (de 4 sur 4 pixels chacune),
# commence avec le planeur, le clignotant et le bloc du programme de
# départ. À chaque génération : une cellule vivante avec 2 ou 3 voisines
# vivantes vit, une cellule morte avec exactement 3 voisines naît, et
# tout le reste meurt ou reste mort (les cellules hors de la grille sont
# mortes). Montre les générations 0 à 40 comme des images (cellules
# vertes, cadre blanc autour de l'écran) et affiche le nombre de
# cellules vivantes toutes les 10 générations.
# ATTENDU:
# Génération 0 : 12 vivantes
# Génération 10 : 12 vivantes
# Génération 20 : 12 vivantes
# Génération 30 : 14 vivantes
# Génération 40 : 7 vivantes
# FIN
# Le jeu de la vie
import zm801

LARGEUR = 40
HAUTEUR = 25

grille = [[False] * LARGEUR for y in range(HAUTEUR)]
# un planeur (il avance vers le bas et la droite),
# un clignotant et un bloc
depart = [(3, 2), (4, 3), (2, 4), (3, 4),
          (4, 4), (31, 5), (32, 5), (33, 5),
          (7, 13), (8, 13), (7, 14), (8, 14)]
for x, y in depart:
    grille[y][x] = True


def voisines(grille, x, y):
    """Les cellules vivantes autour de (x, y)."""
    # À FAIRE : compte les huit cellules autour,
    # en sautant celles qui sont hors de la grille.
    return 0


def etape(grille):
    """La génération suivante, dans une nouvelle grille."""
    # À FAIRE : construis une nouvelle grille avec les trois règles.
    return grille


zm801.screen()
for generation in range(41):
    if generation > 0:
        grille = etape(grille)
    # À FAIRE : dessine les cellules et le cadre, show().
    if generation % 10 == 0:
        vivantes = sum(r.count(True) for r in grille)
        print(f"Génération {generation} : {vivantes} vivantes")
