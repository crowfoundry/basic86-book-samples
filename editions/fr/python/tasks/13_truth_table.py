# DÉFI: La table de vérité
# POINTS: 10
# LIVRE: 13
# BUT: Affiche la table de vérité de and et de or pour les quatre paires de
# True et de False, en colonnes alignées. Utilise str() avant de
# compléter avec des espaces : f"{str(a):<6}", parce qu'un bool complété
# directement s'affiche 1 ou 0.
# ATTENDU:
# a     b     and   or
# True  True  True  True
# True  False False True
# False True  False True
# False False False False
# FIN
# La table de vérité de and et de or
print(f"{'a':<6}{'b':<6}{'and':<6}or")
a = True
b = True
print(f"{str(a):<6}{str(b):<6}{str(a and b):<6}{a or b}")
# À FAIRE : les trois autres paires.
