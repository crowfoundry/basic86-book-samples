# Une toute petite aventure : un dict de
# salles, chacune avec une description et un
# dict de sorties.
salles = {
    "couloir": {
        "description":
            "Tu es dans le couloir.",
        "sorties": {"nord": "bibliothèque",
                    "est": "salle 14"},
    },
    "bibliothèque": {
        "description":
            "Tu es dans la bibliothèque.",
        "sorties": {"sud": "couloir",
                    "est": "réserve"},
    },
    "réserve": {
        "description":
            "Tu es dans la réserve.",
        "sorties": {"ouest": "bibliothèque"},
    },
    "salle 14": {
        "description":
            "Tu es en salle 14.",
        "sorties": {"ouest": "couloir"},
    },
}


def decrire(ici):
    salle = salles[ici]
    portes = ", ".join(salle["sorties"])
    print(salle["description"], "Portes :",
          portes + ".")


ici = "couloir"
biscuit_dans = "réserve"  # là où il est
a_le_biscuit = False
decrire(ici)
while True:
    commande = input("> ")
    sorties = salles[ici]["sorties"]
    if commande == "quitter":
        print("Au revoir !")
        break
    elif commande in sorties:
        ici = sorties[commande]
        decrire(ici)
    elif commande == "regarder":
        decrire(ici)
    elif commande == "prendre":
        if ici == biscuit_dans:
            a_le_biscuit = True
            biscuit_dans = ""
            print("Tu prends le biscuit.")
        else:
            print("Pas de biscuit ici.")
    elif commande in ["nord", "sud",
                      "est", "ouest"]:
        print(f"Pas de porte côté {commande}.")
    else:
        print("Désolé, je ne comprends pas.")
    if ici == "salle 14" and a_le_biscuit:
        print("Option mange le biscuit.",
              "Tu as gagné !")
        break
