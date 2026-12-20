# Les années bissextiles de 1984 à 2028.
def est_bissextile(annee):
    if annee % 400 == 0:
        return True
    return annee % 4 == 0 and annee % 100 != 0


nombre = 0
for annee in range(1984, 2029):
    if est_bissextile(annee):
        print(annee, end=" ")
        nombre = nombre + 1
print()
print(nombre, "années bissextiles")
