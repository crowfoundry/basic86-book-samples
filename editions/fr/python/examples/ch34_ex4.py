def travail(nom, tache):
    nombre = 0
    while True:
        nombre += 1
        yield f"{nom} {tache} {nombre}"

travaux = [
    travail("Pia", "tricote le rang"),
    travail("Edgar", "dessine le pixel"),
    travail("Lina", "dit encore")]
for numero_tour in range(1, 3):
    print("Tour", numero_tour)
    for travail in travaux:
        print("  " + next(travail))
