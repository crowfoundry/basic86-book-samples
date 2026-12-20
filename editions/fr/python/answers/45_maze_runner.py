# Le coureur du labyrinthe : de la porte S
# jusqu'à Option B, en essayant et en
# revenant en arrière.
import zm801

plan = ["#########",
        "#S..#...#",
        "#.#.#.#.#",
        "#.#...#.#",
        "#.#####.#",
        "#...#..B#",
        "#########"]
labyrinthe = [list(r) for r in plan]


def resoudre(x, y):
    """True si B est atteignable de (x, y)."""
    if labyrinthe[y][x] == "B":
        return True
    if labyrinthe[y][x] != ".":
        return False  # un mur, ou déjà passé
    labyrinthe[y][x] = "*"  # sur le chemin
    # droite et bas, puis gauche et haut
    if (resoudre(x + 1, y)
            or resoudre(x, y + 1)):
        return True
    if (resoudre(x - 1, y)
            or resoudre(x, y - 1)):
        return True
    labyrinthe[y][x] = "."  # cul-de-sac
    return False


# la porte est du sol pendant la recherche
labyrinthe[1][1] = "."
resoudre(1, 1)
labyrinthe[1][1] = "S"

pas = 1  # le dernier pas sur B
for rangee in labyrinthe:
    print("".join(rangee))
    pas += rangee.count("*")
print("Pas :", pas)

zm801.screen()
couleurs = {"#": 15, "*": 6, "S": 6, "B": 2}
for y in range(len(labyrinthe)):
    for x in range(len(labyrinthe[y])):
        case = labyrinthe[y][x]
        if case in couleurs:
            gauche = 35 + x * 10
            haut = 15 + y * 10
            couleur = couleurs[case]
            zm801.rect(gauche, haut, 10, 10,
                       couleur, fill=True)
