for rangee in range(3):
    ligne = ""
    for colonne in range(8):
        if (rangee + colonne) % 2 == 0:
            ligne += "#"
        else:
            ligne += "."
    print(ligne)
