# Labirinta skrējējs: no durvīm S līdz
# Opcijai B, izmēģinot un atkāpjoties.
import zm801

plans = ["#########",
         "#S..#...#",
         "#.#.#.#.#",
         "#.#...#.#",
         "#.#####.#",
         "#...#..B#",
         "#########"]
labirints = [list(rinda) for rinda in plans]


def atrisinat(x, y):
    """True, ja no (x, y) var tikt līdz B."""
    if labirints[y][x] == "B":
        return True
    if labirints[y][x] != ".":
        return False  # siena vai jau bijām
    labirints[y][x] = "*"  # pagaidām uz ceļa
    # pa labi, uz leju, pa kreisi, augšup
    if (atrisinat(x + 1, y)
            or atrisinat(x, y + 1)):
        return True
    if (atrisinat(x - 1, y)
            or atrisinat(x, y - 1)):
        return True
    labirints[y][x] = "."  # strupceļš: atpakaļ
    return False


# meklējot durvis ir grīda
labirints[1][1] = "."
atrisinat(1, 1)
labirints[1][1] = "S"

soli = 1  # pēdējais solis uz B
for rinda in labirints:
    print("".join(rinda))
    soli += rinda.count("*")
print("Soļi:", soli)

zm801.screen()
krasas = {"#": 15, "*": 6, "S": 6, "B": 2}
for y in range(len(labirints)):
    for x in range(len(labirints[y])):
        lauc = labirints[y][x]
        if lauc in krasas:
            kreisa = 35 + x * 10
            augsa = 15 + y * 10
            krasa = krasas[lauc]
            zm801.rect(kreisa, augsa, 10, 10,
                       krasa, fill=True)
