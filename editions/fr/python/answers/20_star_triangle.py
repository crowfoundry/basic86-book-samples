# Un triangle d'étoiles, avec une boucle dans
# une boucle.
for rangee in range(1, 6):
    # la boucle intérieure : rangee étoiles
    for etoile in range(rangee):
        print("*", end="")
    print()  # termine la rangée
