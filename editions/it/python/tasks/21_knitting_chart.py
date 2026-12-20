# MISSIONE: Lo schema della maglia
# PUNTI: 15
# LIBRO: 17
# OBIETTIVO: Stampa lo schema a rombo di Pia, 9 per 9, in una cornice. Un quadretto
# è # quando la sua distanza dal centro (righe più colonne) è
# esattamente 4, o quando è il centro stesso; altrimenti è un punto.
# ATTESO:
# +---------+
# |....#....|
# |...#.#...|
# |..#...#..|
# |.#.....#.|
# |#...#...#|
# |.#.....#.|
# |..#...#..|
# |...#.#...|
# |....#....|
# +---------+
# FINE
# Lo schema a rombo di Pia
print("+" + "-" * 9 + "+")
for riga in range(9):
    testo = "|"
    for colonna in range(9):
        # TODO: # o . per questo quadretto.
        testo = testo + "."
    print(testo + "|")
print("+" + "-" * 9 + "+")
