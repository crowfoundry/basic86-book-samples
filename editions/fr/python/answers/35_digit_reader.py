# Le lecteur de chiffres : compare chaque
# tache aux dix modèles propres. Le modèle qui
# a le moins de pixels différents gagne.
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
    nombre = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                nombre += 1
    return nombre


def dessiner(image, gauche, haut, couleur):
    """Dessine une image, 6 pixels par case."""
    for y in range(8):
        for x in range(8):
            if image[y][x] == "#":
                zm801.rect(gauche + x * 6,
                           haut + y * 6,
                           6, 6, couleur,
                           fill=True)


etagere = ""
for i, tache in enumerate(taches):
    meilleur = 0
    moins = 64  # le maximum possible
    for chiffre in range(10):
        net = zm801.image(f"digit{chiffre}")
        d = differences(tache, net)
        if d < moins:
            meilleur = chiffre
            moins = d
    print(f"Tache {i + 1} : un {meilleur}",
          f"({moins} pixels différents)")
    etagere = etagere + str(meilleur)
print("Étagère", etagere)

# la dernière tache à côté de son modèle
zm801.screen()
dessiner(taches[-1], 24, 26, 15)
dessiner(zm801.image(f"digit{meilleur}"),
         88, 26, 2)
