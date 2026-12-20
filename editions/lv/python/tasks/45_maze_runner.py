# UZDEVUMS: Labirinta skrējējs
# PUNKTI: 20
# GRĀMATA: 37
# MĒRĶIS: Atrodi ceļu no durvīm S līdz Opcijai B ar rekursīvu `atrisinat(x, y)`,
# kas izmēģina pa labi, uz leju, pa kreisi, uz augšu, atzīmē ceļu ar `*`
# un strupceļos atzīmi nodzēš. Izvadi atrisināto labirintu un soļus, un
# uzzīmē to: sienas baltas, ceļš un durvis oranži, Opcija zaļa, 10
# pikseļu lauciņi no (35, 15).
# SAGAIDĀMS:
# #########
# #S**#***#
# #.#*#*#*#
# #.#***#*#
# #.#####*#
# #...#..B#
# #########
# Soļi: 14
# BEIGAS
# Labirinta skrējējs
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
    # TODO: True uz B, False uz sienas vai atzīmēta
    # lauciņa; atzīmē, izmēģini pa labi, uz leju,
    # pa kreisi, uz augšu; ja nekas neder, nodzēs
    # atzīmi un atdod False.
    return False


labirints[1][1] = "."  # meklējot durvis ir grīda
atrisinat(1, 1)
labirints[1][1] = "S"
for rinda in labirints:
    print("".join(rinda))
