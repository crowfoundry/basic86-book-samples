def viva(cuadricula, x, y):
    if y < 0 or y >= len(cuadricula):
        return False
    if x < 0 or x >= len(cuadricula[y]):
        return False
    return cuadricula[y][x] == "#"

def vecinos(cuadricula, x, y):
    recuento = 0
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if (dx, dy) == (0, 0):
                continue
            vx, vy = x + dx, y + dy
            if viva(cuadricula, vx, vy):
                recuento += 1
    return recuento

def paso(cuadricula):
    nueva = []
    for y in range(len(cuadricula)):
        fila = ""
        for x in range(len(cuadricula[y])):
            n = vecinos(cuadricula, x, y)
            vive = viva(cuadricula, x, y)
            if n == 3 or (n == 2 and vive):
                fila += "#"
            else:
                fila += "."
        nueva.append(fila)
    return nueva

cuadricula = [".....", ".....", ".###.",
              ".....", "....."]
guardadas = []
for generacion in range(3):
    guardadas.append(cuadricula)
    cuadricula = paso(cuadricula)
for y in range(len(cuadricula)):
    filas = [una[y] for una in guardadas]
    print("   ".join(filas))
