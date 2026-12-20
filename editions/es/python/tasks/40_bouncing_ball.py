# RETO: La pelota que rebota
# PUNTOS: 15
# LIBRO: 32
# OBJETIVO: Escribe una clase Pelota (x, y, dx, dy, radio 4) con mover() y
# dibujar(). mover() rebota en los bordes de la pantalla de 160 por 100:
# si la siguiente posición se saliera de 4 a 155 a lo ancho o de 4 a 95
# a lo alto, invierte ese paso y cuenta un rebote. Empieza en (10, 10)
# con paso (3, 2). Muestra 60 fotogramas: borra, mueve, dibuja un marco
# blanco alrededor de la pantalla y la pelota naranja, show(). Escribe
# la posición final y el número de rebotes.
# ESPERADO:
# Tras 60 fotogramas: x = 118, y = 58, rebotes: 2
# FIN
# Una pelota que rebota
import zm801


class Pelota:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.radio = 4
        self.rebotes = 0

    def mover(self):
        # POR HACER: rebota en los bordes y cuéntalo.
        self.x += self.dx
        self.y += self.dy

    def dibujar(self):
        zm801.circle(self.x, self.y, self.radio, 6, fill=True)


zm801.screen()
pelota = Pelota(10, 10, 3, 2)
for fotograma in range(60):
    pelota.mover()
    pelota.dibujar()
    zm801.show()
# POR HACER: borra antes de dibujar, añade el
# marco blanco, y escribe la posición y los
# rebotes.
