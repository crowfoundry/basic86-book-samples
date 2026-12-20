import zm801

class Personaggio:
    def __init__(self, immagine, x, y, dx, dy,
                 colore):
        self.immagine = immagine
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.colore = colore

    def muovi(self):
        self.x += self.dx
        self.y += self.dy

    def disegna(self):
        zm801.load(self.immagine, self.x,
                   self.y, self.colore)

cuore = zm801.image("heart")
cuori = [Personaggio(cuore, 0, 0, 4, 2, 6),
         Personaggio(cuore, 150, 0, -3, 2, 2),
         Personaggio(cuore, 76, 92, 0, -2, 15)]
zm801.screen()
for fotogramma in range(25):
    zm801.cls()
    for s in cuori:
        s.muovi()
        s.disegna()
    zm801.show()
