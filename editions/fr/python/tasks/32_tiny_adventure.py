# DÉFI: Une toute petite aventure
# POINTS: 20
# LIVRE: 25
# BUT: Fabrique un jeu d'aventure en texte à partir d'un dict de salles.
# Chaque salle a une description et ses sorties (un dict d'une direction
# vers une salle). Lis des commandes jusqu'à quitter : une direction te
# déplace s'il y a une sortie, regarder répète la description, prendre
# ramasse le biscuit s'il est là, et les commandes inconnues reçoivent
# une réponse polie. Trouver Option en salle 14 avec le biscuit termine
# le jeu.
# ENTRÉE:
# ouest
# nord
# est
# prendre
# regarder
# ouest
# sud
# est
# quitter
# FIN
# ATTENDU:
# Tu es dans le couloir. Portes : nord, est.
# > Pas de porte côté ouest.
# > Tu es dans la bibliothèque. Portes : sud, est.
# > Tu es dans la réserve. Portes : ouest.
# > Tu prends le biscuit.
# > Tu es dans la réserve. Portes : ouest.
# > Tu es dans la bibliothèque. Portes : sud, est.
# > Tu es dans le couloir. Portes : nord, est.
# > Tu es en salle 14. Portes : ouest.
# Option mange le biscuit. Tu as gagné !
# FIN
# Une toute petite aventure
salles = {
    "couloir": {
        "description": "Tu es dans le couloir.",
        "sorties": {"nord": "bibliothèque", "est": "salle 14"},
    },
    "bibliothèque": {
        "description": "Tu es dans la bibliothèque.",
        "sorties": {"sud": "couloir", "est": "réserve"},
    },
    "réserve": {
        "description": "Tu es dans la réserve.",
        "sorties": {"ouest": "bibliothèque"},
    },
    "salle 14": {
        "description": "Tu es en salle 14.",
        "sorties": {"ouest": "couloir"},
    },
}

ici = "couloir"
a_le_biscuit = False  # le biscuit est dans la réserve
salle = salles[ici]
print(salle["description"], "Portes :", ", ".join(salle["sorties"]) + ".")
# À FAIRE : lis des commandes avec input("> ") jusqu'à quitter :
# les directions, regarder, prendre, et une réponse polie pour
# tout le reste. Option en salle 14 + biscuit = gagné.
