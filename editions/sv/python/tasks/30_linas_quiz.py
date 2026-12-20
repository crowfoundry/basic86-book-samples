# UPPGIFT: Linas frågesport
# POÄNG: 15
# BOK: 23
# MÅL: Fråga Lina de fyra uträkningarna i listan, läs in hennes svar, säg
# rätt eller fel (med det rätta svaret), och skriv ut poängen.
# INDATA:
# 7
# 10
# 4
# 12
# SLUT
# FÖRVÄNTAT:
# 3 + 4 = Rätt!
# 2 x 5 = Rätt!
# 10 - 7 = Fel, det är 3.
# 6 + 6 = Rätt!
# Poäng: 3 av 4
# SLUT
# Linas frågesport
fragor = ["3 + 4", "2 x 5", "10 - 7", "6 + 6"]
svaren = [7, 10, 3, 12]

poang = 0
gissning = int(input(fragor[0] + " = "))
if gissning == svaren[0]:
    print("Rätt!")
# TODO: ställ alla fyra frågorna med en loop,
# säg vad som är fel, och skriv ut poängen.
