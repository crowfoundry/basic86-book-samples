# RETO: La figura del revés
# PUNTOS: 15
# LIBRO: 27
# OBJETIVO: Escribe la figura de la bandera de Edgar, de 5 por 5, luego su imagen
# en espejo y luego la figura girada un cuarto de vuelta en el sentido
# de las agujas del reloj, con una línea vacía entre ellas. Dibuja
# también la figura girada en la pantalla: cuadrados blancos de 8 por 8
# para cada #, con la esquina de arriba a la izquierda en (60, 30).
# ESPERADO:
# #####
# ####.
# #####
# #....
# #....
#
# #####
# .####
# #####
# ....#
# ....#
#
# #####
# ..###
# ..###
# ..###
# ..#.#
# FIN
# La figura de la bandera de Edgar
import zm801

figura = ["#####",
          "####.",
          "#####",
          "#....",
          "#...."]

for fila in figura:
    print(fila)
print()
# POR HACER: la imagen en espejo, una línea
# vacía, la figura girada, y la figura girada
# en la pantalla.
