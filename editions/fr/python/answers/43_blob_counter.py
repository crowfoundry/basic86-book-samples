# Compter les taches d'encre d'une page
# scannée.
page = ["##......#...",
        "##.....###..",
        "........#...",
        "..#.........",
        ".###....##..",
        "..#.....##..",
        "............",
        "#.........##"]

# un texte ne peut pas être changé, alors on
# fait une grille de listes que remplir peut
# marquer
grille = [list(r) for r in page]
hauteur = len(grille)
largeur = len(grille[0])


def remplir(x, y):
    """Marque une tache, rend sa taille."""
    if not 0 <= x < largeur:
        return 0  # hors de la page
    if not 0 <= y < hauteur:
        return 0
    if grille[y][x] != "#":
        return 0  # vide, ou déjà marquée
    grille[y][x] = "o"  # comptée
    return (1 + remplir(x + 1, y)
            + remplir(x - 1, y)
            + remplir(x, y + 1)
            + remplir(x, y - 1))


tailles = []
for y in range(hauteur):
    for x in range(largeur):
        if grille[y][x] == "#":
            tailles.append(remplir(x, y))

tailles.sort(reverse=True)
print("Taches :", len(tailles))
print("Tailles :",
      " ".join(str(t) for t in tailles))
print("La plus grande :", tailles[0])
