# MISSIONE: Fuga dal labirinto
# PUNTI: 20
# LIBRO: 37
# OBIETTIVO: Trova la strada dalla porta S fino a Option B con un risolvi(x, y)
# ricorsivo che prova destra, giù, sinistra, su, segna il percorso con *
# e toglie il segno dai vicoli ciechi. Stampa il labirinto risolto e i
# passi, e disegnalo: muri bianchi, percorso e porta arancioni, Option
# verde, celle da 10 pixel a partire da (35, 15).
# ATTESO:
# #########
# #S**#***#
# #.#*#*#*#
# #.#***#*#
# #.#####*#
# #...#..B#
# #########
# Passi: 14
# FINE
# Fuga dal labirinto
import zm801

pianta = ["#########",
          "#S..#...#",
          "#.#.#.#.#",
          "#.#...#.#",
          "#.#####.#",
          "#...#..B#",
          "#########"]
labirinto = [list(riga) for riga in pianta]


def risolvi(x, y):
    """True se da (x, y) si arriva a B."""
    # TODO: True su B, False su un muro o su una
    # cella segnata; segna, prova destra, giù,
    # sinistra, su; se niente funziona, togli il
    # segno e restituisci False.
    return False


labirinto[1][1] = "."  # mentre si cerca, la porta è pavimento
risolvi(1, 1)
labirinto[1][1] = "S"
for riga in labirinto:
    print("".join(riga))
