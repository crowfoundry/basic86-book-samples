# La caisse prudente : les mauvaises lignes
# sont signalées, les bons prix additionnés.
liste_prix = []
for numero in range(1, 7):
    ligne = input()
    try:
        prix = int(ligne)
        if prix < 0:
            raise ValueError(
                "pas de prix négatif")
    except ValueError as e:
        print(f"Ligne {numero} :", repr(ligne),
              f"n'est pas un prix ({e})")
    else:
        liste_prix.append(prix)

print(f"{len(liste_prix)} prix,",
      f"total {sum(liste_prix)} c")
print(f"Le plus cher : {max(liste_prix)} c")
