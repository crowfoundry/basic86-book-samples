# UPPGIFT: Den noggranna kassan
# POÄNG: 15
# BOK: 33
# MÅL: Läs in sex prisrader. Gör om varje rad till en int inuti try; negativa
# priser kastar ett eget ValueError("negativa priser finns inte").
# Rapportera felaktiga rader med orsaken, lägg ihop de bra, och skriv ut
# det dyraste.
# INDATA:
# 85
# 8O
# 120
#
# -30
# 45
# SLUT
# FÖRVÄNTAT:
# Rad 2: '8O' är inget pris (invalid literal for int() with base 10: '8O')
# Rad 4: '' är inget pris (invalid literal for int() with base 10: '')
# Rad 5: '-30' är inget pris (negativa priser finns inte)
# 3 priser, summa 250 c
# Dyrast: 120 c
# SLUT
# Den noggranna kassan
priser = []
for nummer in range(1, 7):
    textrad = input()
    # TODO: fånga ValueError, vägra negativa
    # priser, och rapportera felaktiga rader.
    priser.append(int(textrad))

print(f"{len(priser)} priser, summa {sum(priser)} c")
print(f"Dyrast: {max(priser)} c")
