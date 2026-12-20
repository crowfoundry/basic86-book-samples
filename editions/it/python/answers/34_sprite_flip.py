# Lo sprite bandiera di Edgar: com'è, allo
# specchio e girato di un quarto.
import zm801

sprite = ["#####",
          "####.",
          "#####",
          "#....",
          "#...."]

for riga in sprite:
    print(riga)
print()

for riga in sprite:
    print(riga[::-1])  # ogni riga al contrario
print()

# la riga c dello sprite girato è la colonna c
# di quello vecchio, letta dal basso in su
girato = []
for c in range(5):
    girato.append("".join(sprite[4 - r][c]
                          for r in range(5)))
for riga in girato:
    print(riga)

zm801.screen()
for y in range(5):
    for x in range(5):
        if girato[y][x] == "#":
            zm801.rect(60 + x * 8, 30 + y * 8,
                       8, 8, 15, fill=True)
