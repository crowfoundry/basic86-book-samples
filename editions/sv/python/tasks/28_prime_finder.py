# UPPGIFT: Primtalsletaren
# POÄNG: 15
# BOK: 21
# MÅL: Skriv ar_primtal(n) som provar delare från 2 så länge d * d <= n, och
# skriv ut primtalen från 1 till 50 på en rad, och sedan hur många.
# FÖRVÄNTAT:
# 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
# 15 primtal
# SLUT
# Primtalen från 1 till 50
def ar_primtal(n):
    # TODO: prova delarna från 2 så länge
    # d * d <= n.
    return n % 2 == 1


antal = 0
for n in range(1, 51):
    if ar_primtal(n):
        print(n, end=" ")
        antal = antal + 1
print()
print(antal, "primtal")
