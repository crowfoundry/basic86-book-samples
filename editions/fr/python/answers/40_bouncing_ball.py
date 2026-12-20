# Une balle qui rebondit tout autour de
# l'écran.
import zm801


class Balle:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.rayon = 4
        self.rebonds = 0

    def deplacer(self):
        # le centre reste de 4 à 155 en largeur
        # et de 4 à 95 en hauteur, donc toute
        # la balle est toujours sur l'écran
        if not 4 <= self.x + self.dx <= 155:
            self.dx = -self.dx  # demi-tour
            self.rebonds += 1
        if not 4 <= self.y + self.dy <= 95:
            self.dy = -self.dy
            self.rebonds += 1
        self.x += self.dx
        self.y += self.dy

    def dessiner(self):
        zm801.circle(self.x, self.y,
                     self.rayon, 6, fill=True)


zm801.screen()
balle = Balle(10, 10, 3, 2)
for tour in range(60):
    zm801.cls()  # effacer, puis dessiner
    balle.deplacer()
    zm801.rect(0, 0, 160, 100, 15)
    balle.dessiner()
    zm801.show()

print(f"Après 60 images : x = {balle.x},",
      f"y = {balle.y},",
      f"rebonds : {balle.rebonds}")
