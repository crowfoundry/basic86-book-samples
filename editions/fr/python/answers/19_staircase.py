# L'escalier cassé.
for marche in range(1, 21):
    if marche == 13:
        continue  # cassée : on la saute
    if marche == 17:
        print()   # termine la ligne
        print("Option dort sur la marche 17.")
        break     # on arrête de monter
    print(marche, end=" ")
