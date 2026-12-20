# UZDEVUMS: Garie gadi
# PUNKTI: 15
# GRĀMATA: 21
# MĒRĶIS: Uzraksti `ir_garais(gads)`: dalās ar 4, bet nedalās ar 100, vai dalās
# ar 400. Vienā rindā izvadi visus garos gadus no 1984 līdz 2028, tad
# --- cik to ir.
# SAGAIDĀMS:
# 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028
# 12 garie gadi
# BEIGAS
# Garie gadi
def ir_garais(gads):
    # TODO: viss noteikums, ne tikai puse.
    return gads % 4 == 0


skaits = 0
for gads in range(1984, 2029):
    if ir_garais(gads):
        print(gads, end=" ")
        # TODO: saskaiti arī garos gadus.
print()
print(skaits, "garie gadi")
