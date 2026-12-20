# RETO: La figura del revés
# PUNTOS: 15
# LIBRO: 27
# OBJETIVO: Muestra la R de Edgar en una cuadrícula de 5 × 5, luego su reflejo y
# por último la R original girada 90° en el sentido de las agujas del
# reloj. Deja una línea vacía entre las figuras. Dibuja la R girada en
# pantalla a partir de (60, 30). Usa un cuadrado blanco de 8 × 8 píxeles
# por cada #.
# ESPERADO:
# ####.
# #...#
# ####.
# #..#.
# #...#
#
# .####
# #...#
# .####
# .#..#
# #...#
#
# #####
# ..#.#
# ..#.#
# .##.#
# #..#.
# FIN
# La letra R de Edgar
import zm801

figura = ["####.",
          "#...#",
          "####.",
          "#..#.",
          "#...#"]

for fila in figura:
    print(fila)
print()
# POR HACER: la imagen en espejo, una línea
# vacía, la figura girada, y la figura girada
# en la pantalla.
