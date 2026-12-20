salles = {
    "couloir": {"nord": "bibliothèque"},
    "bibliothèque": {"sud": "couloir",
                     "est": "réserve"},
    "réserve": {"ouest": "bibliothèque"},
}
ici = "couloir"
while True:
    print("Tu es ici :", ici)
    commande = input("> ")
    if commande == "stop":
        break
    portes = salles[ici]
    if commande in portes:
        ici = portes[commande]
    else:
        print("Pas de porte :", commande)
