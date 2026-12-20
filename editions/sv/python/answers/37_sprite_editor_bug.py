# Figurritaren, med åtta riktiga rader.
# [[0] * 8] * 8 vore en rad med åtta lappar.
rutnat = [[0] * 8 for rad in range(8)]

for i in range(8):
    rutnat[i][i] = 1  # måla diagonalen

malade = 0
for rad in rutnat:
    textrad = ""
    for pixel in rad:
        if pixel == 1:
            textrad += "#"
            malade += 1
        else:
            textrad += "."
    print(textrad)
print("Målade:", malade)

# kopiera varje rad, inte bara den yttre listan
kopia = [rad[:] for rad in rutnat]
kopia[0][1] = 1  # måla bara kopian
print("Kopian har egna rader:",
      rutnat[0][1] == 0)
