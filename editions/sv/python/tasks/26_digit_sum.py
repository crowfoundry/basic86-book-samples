# UPPGIFT: Siffersumman
# POÄNG: 10
# BOK: 21
# MÅL: Skriv siffersumma(n) som returnerar summan av siffrorna i n med % och
# // (inte text). Skriv ut den för 1986, 2026 och 99999.
# FÖRVÄNTAT:
# 1986: 24
# 2026: 10
# 99999: 45
# SLUT
# Summan av ett tals siffror
def siffersumma(n):
    totalt = 0
    # TODO: lägg ihop varje siffra, inte bara den
    # sista.
    totalt = totalt + n % 10
    return totalt


print("1986:", siffersumma(1986))
print("2026:", siffersumma(2026))
print("99999:", siffersumma(99999))
