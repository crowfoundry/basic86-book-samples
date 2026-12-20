# Edgars Fahnenfigur: wie sie ist, gespiegelt
# und eine Vierteldrehung im Uhrzeigersinn.
import zm801

figur = ["#####",
         "####.",
         "#####",
         "#....",
         "#...."]

for reihe in figur:
    print(reihe)
print()

for reihe in figur:
    print(reihe[::-1])  # jede Reihe rückwärts
print()

# Reihe c der gedrehten Figur ist Spalte c
# der alten, von unten nach oben gelesen
gedreht = []
for c in range(5):
    gedreht.append("".join(figur[4 - r][c]
                           for r in range(5)))
for reihe in gedreht:
    print(reihe)

zm801.screen()
for y in range(5):
    for x in range(5):
        if gedreht[y][x] == "#":
            zm801.rect(60 + x * 8, 30 + y * 8,
                       8, 8, 15, fill=True)
