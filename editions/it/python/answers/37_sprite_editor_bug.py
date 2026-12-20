# L'editor di sprite, con otto righe vere.
# [[0] * 8] * 8: una riga, otto etichette.
griglia = [[0] * 8 for riga in range(8)]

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

# copia ogni riga, non solo la lista di fuori
copia = [riga[:] for riga in griglia]
copia[0][1] = 1  # dipingi solo la copia
print("La copia ha le sue righe:",
      griglia[0][1] == 0)
