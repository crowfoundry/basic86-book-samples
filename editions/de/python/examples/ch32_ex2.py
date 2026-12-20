import zm801

class Spielfigur:
    def __init__(self, bild, x, y, dx, dy,
                 farbe):
        self.bild = bild
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.farbe = farbe

    def bewegen(self):
        self.x += self.dx
        self.y += self.dy

    def zeichnen(self):
        zm801.load(self.bild, self.x,
                   self.y, self.farbe)

herz = zm801.image("heart")
figuren = [Spielfigur(herz, 0, 0, 4, 2, 6),
           Spielfigur(herz, 150, 0, -3, 2, 2),
           Spielfigur(herz, 76, 92, 0, -2, 15)]
zm801.screen()
for bild in range(25):
    zm801.cls()
    for s in figuren:
        s.bewegen()
        s.zeichnen()
    zm801.show()
