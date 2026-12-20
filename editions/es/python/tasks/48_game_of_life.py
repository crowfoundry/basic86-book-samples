# RETO: El Juego de la Vida
# PUNTOS: 20
# LIBRO: 40
# OBJETIVO: En una cuadrícula de 40 por 25 células (de 4 por 4 píxeles cada una),
# empieza con el planeador, el parpadeador y el bloque del programa
# inicial. En cada generación, una célula viva con 2 o 3 vecinas vivas
# sigue viva, una célula muerta con exactamente 3 nace, y todas las
# demás mueren o siguen muertas (las células de fuera de la cuadrícula
# están muertas). Muestra las generaciones de la 0 a la 40 como
# fotogramas (células verdes, marco blanco alrededor de la pantalla) y
# escribe cuántas células vivas hay cada 10 generaciones.
# ESPERADO:
# Generación 0: 12 vivas
# Generación 10: 12 vivas
# Generación 20: 12 vivas
# Generación 30: 14 vivas
# Generación 40: 7 vivas
# FIN
# El Juego de la Vida
import zm801

ANCHO = 40
ALTO = 25

cuadricula = [[False] * ANCHO for y in range(ALTO)]
# un planeador (se arrastra hacia abajo y a la
# derecha), un parpadeador y un bloque
inicio = [(3, 2), (4, 3), (2, 4), (3, 4),
          (4, 4), (31, 5), (32, 5), (33, 5),
          (7, 13), (8, 13), (7, 14), (8, 14)]
for x, y in inicio:
    cuadricula[y][x] = True


def vecinos(cuadricula, x, y):
    """Células vivas alrededor de (x, y)."""
    # POR HACER: cuenta las ocho celdas de
    # alrededor, saltándote las de fuera.
    return 0


def paso(cuadricula):
    """La generación siguiente, en una
    cuadrícula nueva."""
    # POR HACER: crea una cuadrícula nueva con las
    # tres reglas.
    return cuadricula


zm801.screen()
for generacion in range(41):
    if generacion > 0:
        cuadricula = paso(cuadricula)
    # POR HACER: dibuja las células y el marco,
    # show().
    if generacion % 10 == 0:
        vivas = sum(fila.count(True)
                    for fila in cuadricula)
        print(f"Generación {generacion}:",
              f"{vivas} vivas")
