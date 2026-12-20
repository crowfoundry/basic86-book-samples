# RETO: El lector de cifras
# PUNTOS: 20
# LIBRO: 27
# OBJETIVO: El escáner de la biblioteca tiene tres cifras de estante emborronadas
# (en el programa inicial, como listas de 8 por 8 cadenas). Compara cada
# una con las plantillas limpias del ZM-801, de zm801.image("digit0") a
# "digit9": cuenta los píxeles que no coinciden, y la plantilla con
# menos diferencias es la respuesta. Escribe la respuesta y el recuento
# de cada mancha, y luego el número del estante. Dibuja la última mancha
# (en blanco) y su mejor plantilla (en verde), una al lado de la otra, a
# 6 píxeles por cuadro, en (24, 26) y (88, 26).
# ESPERADO:
# La mancha 1 parece un 3 (2 píxeles distintos)
# La mancha 2 parece un 7 (4 píxeles distintos)
# La mancha 3 parece un 8 (5 píxeles distintos)
# Estante 378
# FIN
# El lector de cifras
import zm801

manchas = [
    ["...###..", ".##..##.", ".....##.",
     "...###..", ".....##.", ".##..##.",
     "..####..", "......#."],
    ["..#####.", ".....##.", "....##..",
     "#..##...", "..##....", "..##....",
     "..#.....", "..#....."],
    ["..####..", "###..##.", ".##..##.",
     "...###..", ".##..##.", ".##..#..",
     "..####.#", ".#......"],
]


def diferencias(a, b):
    """Cuántos píxeles de a y b difieren."""
    # POR HACER: compara los dibujos píxel a píxel.
    return 0


for fila in zm801.image("digit3"):
    print(fila)
# POR HACER: para cada mancha, busca la plantilla
# con menos diferencias; escríbela y luego el
# número del estante; dibuja la última mancha y
# su plantilla.
