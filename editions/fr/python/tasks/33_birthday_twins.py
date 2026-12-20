# DÉFI: Les jumeaux d'anniversaire
# POINTS: 10
# LIVRE: 26
# BUT: À partir de la liste des paires (prénom, anniversaire), affiche les
# dates que plusieurs membres partagent, avec leurs prénoms, triées par
# date ; puis combien de mois différents apparaissent (avec un ensemble
# en compréhension).
# ATTENDU:
# 03-14 : Pia, Benny
# 11-02 : Edgar, Lina, Kris
# Mois différents : 6
# FIN
# Les jumeaux d'anniversaire
membres = [
    ("Pia", "03-14"), ("Edgar", "11-02"),
    ("Lina", "11-02"), ("Benny", "03-14"),
    ("Option", "07-30"), ("Kris", "11-02"),
    ("Oskar", "05-09"), ("Laura", "01-21"),
    ("Gus", "09-17"),
]

for nom, date in membres:
    print(date + " :", nom)
# À FAIRE : rassemble les prénoms de chaque date dans un dict,
# n'affiche que les dates partagées, triées, puis compte les
# mois différents avec un ensemble en compréhension.
