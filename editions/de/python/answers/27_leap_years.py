# Schaltjahre von 1984 bis 2028.
def ist_schaltjahr(jahr):
    if jahr % 400 == 0:
        return True
    return jahr % 4 == 0 and jahr % 100 != 0


anzahl = 0
for jahr in range(1984, 2029):
    if ist_schaltjahr(jahr):
        print(jahr, end=" ")
        anzahl = anzahl + 1
print()
print(anzahl, "Schaltjahre")
