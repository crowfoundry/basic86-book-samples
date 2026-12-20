# DÉFI: Le prix des billets
# POINTS: 10
# LIVRE: 14
# BUT: Lis un âge et affiche le billet de musée : moins de 7 ans gratuit, de
# 7 à 15 ans enfant 150 c, de 16 à 64 ans adulte 300 c, 65 ans et plus
# senior 150 c. TESTER se sert de la limite 16.
# ENTRÉE:
# 16
# FIN
# ATTENDU:
# Âge 16 : adulte, 300 c
# FIN
# Les billets du musée
age = int(input())

if age < 7:
    sorte = "gratuit"
    prix = 0
else:
    sorte = "enfant"
    prix = 150
# À FAIRE : ajoute les chemins adulte et senior avec elif.

print(f"Âge {age} : {sorte}, {prix} c")
