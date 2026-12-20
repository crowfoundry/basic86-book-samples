# Edgar's flag sprite: as it is, mirrored,
# and turned a quarter clockwise.
import zm801

sprite = ["#####",
          "####.",
          "#####",
          "#....",
          "#...."]

for row in sprite:
    print(row)
print()

for row in sprite:
    print(row[::-1])  # each row backwards
print()

# row c of the turned sprite is column c
# of the old one, read from the bottom up
turned = []
for c in range(5):
    turned.append("".join(sprite[4 - r][c]
                          for r in range(5)))
for row in turned:
    print(row)

zm801.screen()
for y in range(5):
    for x in range(5):
        if turned[y][x] == "#":
            zm801.rect(60 + x * 8, 30 + y * 8,
                       8, 8, 15, fill=True)
