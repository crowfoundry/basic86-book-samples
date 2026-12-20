# UPPGIFT: Biljettpriser
# POÄNG: 10
# BOK: 14
# MÅL: Läs in en ålder och skriv ut museibiljetten: under 7 gratis, 7 till 15
# barn 150 c, 16 till 64 vuxen 300 c, 65 och uppåt pensionär 150 c.
# TESTA använder gränsen 16.
# INDATA:
# 16
# SLUT
# FÖRVÄNTAT:
# Ålder 16: vuxen, 300 c
# SLUT
# Museibiljetter
alder = int(input())

if alder < 7:
    sort = "gratis"
    pris = 0
else:
    sort = "barn"
    pris = 150
# TODO: lägg till vägarna för vuxen och
# pensionär med elif.

print(f"Ålder {alder}: {sort}, {pris} c")
