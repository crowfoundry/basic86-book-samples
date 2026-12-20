# UPPGIFT: Skottår
# POÄNG: 15
# BOK: 21
# MÅL: Skriv ar_skottar(ar): delbart med 4 men inte med 100, eller delbart
# med 400. Skriv ut varje skottår från 1984 till 2028 på en rad, och
# sedan hur många.
# FÖRVÄNTAT:
# 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028
# 12 skottår
# SLUT
# Skottår
def ar_skottar(ar):
    # TODO: hela regeln, inte bara halva.
    return ar % 4 == 0


antal = 0
for ar in range(1984, 2029):
    if ar_skottar(ar):
        print(ar, end=" ")
        # TODO: räkna skottåren också.
print()
print(antal, "skottår")
