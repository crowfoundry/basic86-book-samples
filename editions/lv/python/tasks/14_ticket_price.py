# UZDEVUMS: Biļešu cenas
# PUNKTI: 10
# GRĀMATA: 14
# MĒRĶIS: Nolasi vecumu un izvadi muzeja biļeti: līdz 6 gadiem ieskaitot
# bezmaksas, no 7 līdz 15 bērnu 150 c, no 16 līdz 64 pieaugušo 300 c, no
# 65 seniora 150 c. TESTĒT lieto robežu 16.
# IEVADE:
# 16
# BEIGAS
# SAGAIDĀMS:
# 16 gadi: pieaugušo biļete, 300 c
# BEIGAS
# Muzeja biļetes
vecums = int(input())

if vecums < 7:
    veids = "bezmaksas"
    cena = 0
else:
    veids = "bērnu"
    cena = 150
# TODO: ar elif pieliec pieaugušo un seniora ceļu.

print(f"{vecums} gadi: {veids} biļete, {cena} c")
