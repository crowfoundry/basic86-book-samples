# La somme des chiffres d'un nombre, avec
# % et // au lieu du texte.
def somme_chiffres(n):
    total = 0
    while n > 0:
        total = total + n % 10  # le dernier
        n = n // 10             # on l'enlève
    return total


print("1986 :", somme_chiffres(1986))
print("2026 :", somme_chiffres(2026))
print("99999 :", somme_chiffres(99999))
