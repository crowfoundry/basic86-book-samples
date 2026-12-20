# Le lutin drapeau d'Edgar : tel quel, dans
# le miroir, et tourné d'un quart de tour.
import zm801

lutin = ["#####",
         "####.",
         "#####",
         "#....",
         "#...."]

for rangee in lutin:
    print(rangee)
print()

for rangee in lutin:
    print(rangee[::-1])  # rangée à l'envers
print()

# la rangée c du lutin tourné est la colonne c
# de l'ancien, lue de bas en haut
tourne = []
for c in range(5):
    tourne.append("".join(lutin[4 - r][c]
                          for r in range(5)))
for rangee in tourne:
    print(rangee)

zm801.screen()
for y in range(5):
    for x in range(5):
        if tourne[y][x] == "#":
            zm801.rect(60 + x * 8, 30 + y * 8,
                       8, 8, 15, fill=True)
