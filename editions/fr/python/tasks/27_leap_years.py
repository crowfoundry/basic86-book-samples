# DÉFI: Les années bissextiles
# POINTS: 15
# LIVRE: 21
# BUT: Écris est_bissextile(annee) : divisible par 4 mais pas par 100, ou
# divisible par 400. Affiche toutes les années bissextiles de 1984 à
# 2028 sur une seule ligne, puis combien il y en a.
# ATTENDU:
# 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028
# 12 années bissextiles
# FIN
# Les années bissextiles
def est_bissextile(annee):
    # À FAIRE : toute la règle, pas seulement la moitié.
    return annee % 4 == 0


nombre = 0
for annee in range(1984, 2029):
    if est_bissextile(annee):
        print(annee, end=" ")
        # À FAIRE : compte aussi les années bissextiles.
print()
print(nombre, "années bissextiles")
