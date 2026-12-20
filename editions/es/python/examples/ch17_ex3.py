for fila in range(3):
    linea = ""
    for columna in range(8):
        if (fila + columna) % 2 == 0:
            linea += "#"
        else:
            linea += "."
    print(linea)
