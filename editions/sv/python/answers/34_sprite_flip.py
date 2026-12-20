# Edgars flaggfigur: som den är, speglad,
# och vriden ett kvarts varv medurs.
import zm801

figur = ["#####",
         "####.",
         "#####",
         "#....",
         "#...."]

for rad in figur:
    print(rad)
print()

for rad in figur:
    print(rad[::-1])  # varje rad baklänges
print()

# rad c i den vridna figuren är kolumn c
# i den gamla, läst nerifrån och upp
vand = []
for c in range(5):
    vand.append("".join(figur[4 - r][c]
                        for r in range(5)))
for rad in vand:
    print(rad)

zm801.screen()
for y in range(5):
    for x in range(5):
        if vand[y][x] == "#":
            zm801.rect(60 + x * 8, 30 + y * 8,
                       8, 8, 15, fill=True)
