# MISSIONE: Lo sprite allo specchio
# PUNTI: 15
# LIBRO: 27
# OBIETTIVO: Stampa la R di Edgar su una griglia di 5 × 5, poi la sua immagine allo
# specchio e infine la R originale ruotata di 90° in senso orario.
# Lascia una riga vuota fra i disegni. Disegna sullo schermo la R
# ruotata a partire da (60, 30). Usa un quadrato bianco di 8 × 8 pixel
# per ogni #.
# ATTESO:
# ####.
# #...#
# ####.
# #..#.
# #...#
#
# .####
# #...#
# .####
# .#..#
# #...#
#
# #####
# ..#.#
# ..#.#
# .##.#
# #..#.
# FINE
# La lettera R di Edgar
import zm801

sprite = ["####.",
          "#...#",
          "####.",
          "#..#.",
          "#...#"]

for riga in sprite:
    print(riga)
print()
# TODO: l'immagine allo specchio, una riga vuota,
# lo sprite girato, e lo sprite girato sullo
# schermo.
