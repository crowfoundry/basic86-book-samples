# El Juego de la Vida en una cuadrícula de
# 40 x 25.
import zm801

ANCHO = 40
ALTO = 25

cuadricula = [[False] * ANCHO
              for y in range(ALTO)]
# un planeador (se arrastra hacia abajo y a
# la derecha), un parpadeador y un bloque
inicio = [(3, 2), (4, 3), (2, 4), (3, 4),
          (4, 4), (31, 5), (32, 5), (33, 5),
          (7, 13), (8, 13), (7, 14), (8, 14)]
for x, y in inicio:
    cuadricula[y][x] = True


def vecinos(cuadricula, x, y):
    """Células vivas alrededor de (x, y); fuera
    de la cuadrícula todas están muertas."""
    recuento = 0
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            nx = x + dx
            ny = y + dy
            if dx == 0 and dy == 0:
                continue  # no la propia célula
            if not 0 <= nx < ANCHO:
                continue  # izquierda o derecha
            if not 0 <= ny < ALTO:
                continue  # arriba o abajo
            if cuadricula[ny][nx]:
                recuento += 1
    return recuento


def paso(cuadricula):
    """La generación siguiente, en una
    cuadrícula nueva."""
    nueva = []
    for y in range(ALTO):
        fila = []
        for x in range(ANCHO):
            n = vecinos(cuadricula, x, y)
            fila.append(n == 3 or
                        (cuadricula[y][x]
                         and n == 2))
        nueva.append(fila)
    return nueva


def dibujar(cuadricula):
    zm801.cls()
    for y in range(ALTO):
        for x in range(ANCHO):
            if cuadricula[y][x]:
                zm801.rect(x * 4, y * 4, 4, 4,
                           2, fill=True)
    zm801.rect(0, 0, 160, 100, 15)  # marco
    zm801.show()


zm801.screen()
for generacion in range(41):
    if generacion > 0:
        cuadricula = paso(cuadricula)
    dibujar(cuadricula)
    if generacion % 10 == 0:
        vivas = sum(fila.count(True)
                    for fila in cuadricula)
        print(f"Generación {generacion}:",
              f"{vivas} vivas")
