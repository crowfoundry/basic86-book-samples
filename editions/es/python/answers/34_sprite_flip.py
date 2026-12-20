# La figura de la bandera de Edgar: tal cual,
# en espejo y girada un cuarto de vuelta en el
# sentido de las agujas del reloj.
import zm801

figura = ["#####",
          "####.",
          "#####",
          "#....",
          "#...."]

for fila in figura:
    print(fila)
print()

for fila in figura:
    print(fila[::-1])  # cada fila al revés
print()

# la fila c de la figura girada es la columna
# c de la antigua, leída de abajo arriba
girada = []
for c in range(5):
    girada.append("".join(figura[4 - r][c]
                          for r in range(5)))
for fila in girada:
    print(fila)

zm801.screen()
for y in range(5):
    for x in range(5):
        if girada[y][x] == "#":
            zm801.rect(60 + x * 8, 30 + y * 8,
                       8, 8, 15, fill=True)
