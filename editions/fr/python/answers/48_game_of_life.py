# Le jeu de la vie sur une grille de 40 x 25.
import zm801

LARGEUR = 40
HAUTEUR = 25

grille = [[False] * LARGEUR
          for y in range(HAUTEUR)]
# un planeur (il avance vers le bas et la
# droite), un clignotant et un bloc
depart = [(3, 2), (4, 3), (2, 4), (3, 4),
          (4, 4), (31, 5), (32, 5), (33, 5),
          (7, 13), (8, 13), (7, 14), (8, 14)]
for x, y in depart:
    grille[y][x] = True


def voisines(grille, x, y):
    """Les cellules vivantes autour de (x, y) ;
    hors de la grille, tout est mort."""
    nombre = 0
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            nx = x + dx
            ny = y + dy
            if dx == 0 and dy == 0:
                continue  # pas elle-même
            if not 0 <= nx < LARGEUR:
                continue  # hors des côtés
            if not 0 <= ny < HAUTEUR:
                continue  # hors du haut/bas
            if grille[ny][nx]:
                nombre += 1
    return nombre


def etape(grille):
    """La génération suivante, toute neuve."""
    nouvelle = []
    for y in range(HAUTEUR):
        rangee = []
        for x in range(LARGEUR):
            n = voisines(grille, x, y)
            vit = grille[y][x] and n == 2
            rangee.append(n == 3 or vit)
        nouvelle.append(rangee)
    return nouvelle


def dessiner(grille):
    zm801.cls()
    for y in range(HAUTEUR):
        for x in range(LARGEUR):
            if grille[y][x]:
                zm801.rect(x * 4, y * 4, 4, 4,
                           2, fill=True)
    zm801.rect(0, 0, 160, 100, 15)  # le cadre
    zm801.show()


zm801.screen()
for generation in range(41):
    if generation > 0:
        grille = etape(grille)
    dessiner(grille)
    if generation % 10 == 0:
        vivantes = sum(r.count(True)
                       for r in grille)
        print(f"Génération {generation} :",
              f"{vivantes} vivantes")
