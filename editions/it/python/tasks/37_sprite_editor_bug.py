# MISSIONE: Il bug dell'editor di sprite
# PUNTI: 15
# LIBRO: 29
# OBIETTIVO: L'editor di Edgar crea una griglia vuota 8 per 8 con [[0] * 8] * 8 e
# dipinge la diagonale, ma si riempie tutto il disegno. Crea la griglia
# con le righe separate, dipingi la diagonale, stampala con # e ., conta
# i pixel dipinti e mostra la prova della copia.
# ATTESO:
# #.......
# .#......
# ..#.....
# ...#....
# ....#...
# .....#..
# ......#.
# .......#
# Dipinti: 8
# La copia ha le sue righe: True
# FINE
# L'editor di sprite di Edgar
griglia = [[0] * 8] * 8

for i in range(8):
    griglia[i][i] = 1  # dipingi la diagonale

dipinti = 0
for riga in griglia:
    testo = ""
    for pixel in riga:
        if pixel == 1:
            testo += "#"
            dipinti += 1
        else:
            testo += "."
    print(testo)
print("Dipinti:", dipinti)
# TODO: copia la griglia riga per riga, dipingi la
# copia alla riga 0, colonna 1, e stampa la prova
# della copia.
