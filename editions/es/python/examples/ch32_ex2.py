import zm801

class Figura:
    def __init__(self, imagen, x, y, dx, dy,
                 color):
        self.imagen = imagen
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.color = color

    def mover(self):
        self.x += self.dx
        self.y += self.dy

    def dibujar(self):
        zm801.load(self.imagen, self.x,
                   self.y, self.color)

corazon = zm801.image("heart")
figuras = [Figura(corazon, 0, 0, 4, 2, 6),
           Figura(corazon, 150, 0, -3, 2, 2),
           Figura(corazon, 76, 92, 0, -2, 15)]
zm801.screen()
for fotograma in range(25):
    zm801.cls()
    for f in figuras:
        f.mover()
        f.dibujar()
    zm801.show()
