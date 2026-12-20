# DÉFI: Le chercheur de nombres premiers
# POINTS: 15
# LIVRE: 21
# BUT: Écris est_premier(n) qui essaie les diviseurs à partir de 2 tant que d
# * d <= n, et affiche les nombres premiers de 1 à 50 sur une seule
# ligne, puis combien il y en a.
# ATTENDU:
# 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
# 15 nombres premiers
# FIN
# Les nombres premiers de 1 à 50
def est_premier(n):
    # À FAIRE : essaie les diviseurs à partir de 2 tant que d * d <= n.
    return n % 2 == 1


nombre = 0
for n in range(1, 51):
    if est_premier(n):
        print(n, end=" ")
        nombre = nombre + 1
print()
print(nombre, "nombres premiers")
