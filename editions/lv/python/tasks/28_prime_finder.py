# UZDEVUMS: Pirmskaitļu meklētājs
# PUNKTI: 15
# GRĀMATA: 21
# MĒRĶIS: Uzraksti `ir_pirmskaitlis(n)`, kas izmēģina dalītājus no 2, kamēr `d *
# d <= n`, un vienā rindā izvadi pirmskaitļus no 1 līdz 50, tad --- cik
# to ir.
# SAGAIDĀMS:
# 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
# 15 pirmskaitļi
# BEIGAS
# Pirmskaitļi no 1 līdz 50
def ir_pirmskaitlis(n):
    # TODO: izmēģini dalītājus no 2, kamēr d * d <= n.
    return n % 2 == 1


skaits = 0
for n in range(1, 51):
    if ir_pirmskaitlis(n):
        print(n, end=" ")
        skaits = skaits + 1
print()
print(skaits, "pirmskaitļi")
