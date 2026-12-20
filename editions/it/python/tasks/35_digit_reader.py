# MISSIONE: Il lettore di cifre
# PUNTI: 20
# LIBRO: 27
# OBIETTIVO: Lo scanner della biblioteca ha tre cifre macchiate dello scaffale (nel
# file della missione come liste 8 per 8 di stringhe). Confronta
# ciascuna con i modelli puliti dello ZM-801, da zm801.image("digit0") a
# "digit9": conta i pixel diversi, e il modello con meno differenze è la
# risposta. Stampa la risposta e il numero per ciascuna, poi il numero
# dello scaffale. Disegna l'ultima macchia (bianca) e il suo modello
# migliore (verde) uno accanto all'altro, 6 pixel per quadretto, in (24,
# 26) e (88, 26).
# ATTESO:
# Macchia 1: è un 3 (2 pixel diversi)
# Macchia 2: è un 7 (4 pixel diversi)
# Macchia 3: è un 8 (5 pixel diversi)
# Scaffale 378
# FINE
# Il lettore di cifre
import zm801

macchie = [
    ["...###..", ".##..##.", ".....##.",
     "...###..", ".....##.", ".##..##.",
     "..####..", "......#."],
    ["..#####.", ".....##.", "....##..",
     "#..##...", "..##....", "..##....",
     "..#.....", "..#....."],
    ["..####..", "###..##.", ".##..##.",
     "...###..", ".##..##.", ".##..#..",
     "..####.#", ".#......"],
]


def differenze(a, b):
    """Quanti pixel di a e b sono diversi."""
    # TODO: confronta le immagini pixel per pixel.
    return 0


for riga in zm801.image("digit3"):
    print(riga)
# TODO: per ogni macchia trova il modello con meno
# differenze; stampalo, poi il numero dello
# scaffale; disegna l'ultima macchia e il suo
# modello.
