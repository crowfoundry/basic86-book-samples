# DÉFI: La caisse prudente
# POINTS: 15
# LIVRE: 33
# BUT: Lis six lignes de prix. Transforme chacune en int à l'intérieur d'un
# try ; les prix négatifs lèvent ta propre ValueError("pas de prix
# négatif"). Signale les mauvaises lignes avec la raison, additionne les
# bonnes, et affiche le plus cher.
# ENTRÉE:
# 85
# 8O
# 120
#
# -30
# 45
# FIN
# ATTENDU:
# Ligne 2 : '8O' n'est pas un prix (invalid literal for int() with base 10: '8O')
# Ligne 4 : '' n'est pas un prix (invalid literal for int() with base 10: '')
# Ligne 5 : '-30' n'est pas un prix (pas de prix négatif)
# 3 prix, total 250 c
# Le plus cher : 120 c
# FIN
# La caisse prudente
liste_prix = []
for numero in range(1, 7):
    ligne = input()
    # À FAIRE : attrape la ValueError, refuse les prix
    # négatifs, et signale les mauvaises lignes.
    liste_prix.append(int(ligne))

print(f"{len(liste_prix)} prix, total {sum(liste_prix)} c")
print(f"Le plus cher : {max(liste_prix)} c")
