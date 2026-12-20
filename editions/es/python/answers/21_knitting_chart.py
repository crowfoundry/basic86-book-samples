# El esquema de rombo de Pía, 9 x 9, con marco.
print("+" + "-" * 9 + "+")
for fila in range(9):
    linea = "|"
    for columna in range(9):
        # pasos desde la casilla central (4, 4)
        lejos = (abs(fila - 4)
                 + abs(columna - 4))
        if lejos == 4 or lejos == 0:
            linea = linea + "#"
        else:
            linea = linea + "."
    print(linea + "|")
print("+" + "-" * 9 + "+")
