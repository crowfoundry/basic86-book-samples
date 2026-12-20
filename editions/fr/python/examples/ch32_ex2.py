import zm801

class Lutin:
    def __init__(self, dessin, x, y, dx, dy,
                 couleur):
        self.dessin = dessin
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.couleur = couleur

    def deplacer(self):
        self.x += self.dx
        self.y += self.dy

    def dessiner(self):
        zm801.load(self.dessin, self.x,
                   self.y, self.couleur)

coeur = zm801.image("heart")
lutins = [Lutin(coeur, 0, 0, 4, 2, 6),
          Lutin(coeur, 150, 0, -3, 2, 2),
          Lutin(coeur, 76, 92, 0, -2, 15)]
zm801.screen()
for tour in range(25):
    zm801.cls()
    for s in lutins:
        s.deplacer()
        s.dessiner()
    zm801.show()
