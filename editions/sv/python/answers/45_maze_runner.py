# Labyrintlöparen: från dörren S till
# Option B, genom att prova och backa.
import zm801

plan = ["#########",
        "#S..#...#",
        "#.#.#.#.#",
        "#.#...#.#",
        "#.#####.#",
        "#...#..B#",
        "#########"]
labyrint = [list(rad) for rad in plan]


def los(x, y):
    """True om B kan nås från (x, y)."""
    if labyrint[y][x] == "B":
        return True
    if labyrint[y][x] != ".":
        return False  # en vägg, eller besökt
    labyrint[y][x] = "*"  # på vägen, för nu
    # höger och ner, sedan vänster och upp
    if los(x + 1, y) or los(x, y + 1):
        return True
    if los(x - 1, y) or los(x, y - 1):
        return True
    labyrint[y][x] = "."  # återvändsgränd
    return False


# dörren är golv medan vi letar
labyrint[1][1] = "."
los(1, 1)
labyrint[1][1] = "S"

steg = 1  # det sista steget upp på B
for rad in labyrint:
    print("".join(rad))
    steg += rad.count("*")
print("Steg:", steg)

zm801.screen()
farger = {"#": 15, "*": 6, "S": 6, "B": 2}
for y in range(len(labyrint)):
    for x in range(len(labyrint[y])):
        ruta = labyrint[y][x]
        if ruta in farger:
            vanster = 35 + x * 10
            topp = 15 + y * 10
            farg = farger[ruta]
            zm801.rect(vanster, topp, 10, 10,
                       farg, fill=True)
