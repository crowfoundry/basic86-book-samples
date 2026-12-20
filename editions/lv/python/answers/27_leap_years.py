# Garie gadi no 1984 līdz 2028.
def ir_garais(gads):
    if gads % 400 == 0:
        return True
    return gads % 4 == 0 and gads % 100 != 0


skaits = 0
for gads in range(1984, 2029):
    if ir_garais(gads):
        print(gads, end=" ")
        skaits = skaits + 1
print()
print(skaits, "garie gadi")
