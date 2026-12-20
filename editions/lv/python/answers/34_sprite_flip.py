# Edgara karoga tēls: kāds tas ir, spogulī
# un pagriezts par ceturtdaļapli.
import zm801

tels = ["#####",
        "####.",
        "#####",
        "#....",
        "#...."]

for rinda in tels:
    print(rinda)
print()

for rinda in tels:
    print(rinda[::-1])  # katra rinda otrādi
print()

# pagrieztā tēla rinda c ir vecā kolonna c,
# lasīta no apakšas uz augšu
pagriezts = []
for c in range(5):
    kol = [tels[4 - r][c] for r in range(5)]
    pagriezts.append("".join(kol))
for rinda in pagriezts:
    print(rinda)

zm801.screen()
for y in range(5):
    for x in range(5):
        if pagriezts[y][x] == "#":
            zm801.rect(60 + x * 8, 30 + y * 8,
                       8, 8, 15, fill=True)
