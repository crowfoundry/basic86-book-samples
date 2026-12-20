    ligne = input()
    try:
        prix = int(ligne)
    except ValueError:
        print("Prévu : pas un prix :", ligne)
        continue
