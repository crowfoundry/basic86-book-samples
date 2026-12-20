# Una pelota que rebota por la pantalla.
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
        # el centro va de 4 a 155 a lo ancho
        # y de 4 a 95 a lo alto: así toda la
        # pelota sigue en la pantalla
        if not 4 <= self.x + self.dx <= 155:
            self.dx = -self.dx  # media vuelta
            self.rebotes += 1
        if not 4 <= self.y + self.dy <= 95:
            self.dy = -self.dy
            self.rebotes += 1
        self.x += self.dx
        self.y += self.dy

    def dibujar(self):
        zm801.circle(self.x, self.y,
                     self.radio, 6, fill=True)


zm801.screen()
pelota = Pelota(10, 10, 3, 2)
for fotograma in range(60):
    zm801.cls()  # borrar y luego dibujar
    pelota.mover()
    zm801.rect(0, 0, 160, 100, 15)
    pelota.dibujar()
    zm801.show()

print(f"Tras 60 fotogramas: x = {pelota.x},",
      f"y = {pelota.y},",
      f"rebotes: {pelota.rebotes}")
