# DÉFI: La somme des chiffres
# POINTS: 10
# LIVRE: 21
# BUT: Écris somme_chiffres(n) qui rend la somme des chiffres de n en
# utilisant % et // (pas du texte). Affiche-la pour 1986, 2026 et 99999.
# ATTENDU:
# 1986 : 24
# 2026 : 10
# 99999 : 45
# FIN
# La somme des chiffres d'un nombre
def somme_chiffres(n):
    total = 0
    # À FAIRE : additionne tous les chiffres, pas seulement le dernier.
    total = total + n % 10
    return total


print("1986 :", somme_chiffres(1986))
print("2026 :", somme_chiffres(2026))
print("99999 :", somme_chiffres(99999))
