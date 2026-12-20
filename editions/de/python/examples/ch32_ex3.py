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

    def __lt__(self, anderer):
        return self.y < anderer.y

    def __eq__(self, anderer):
        gleiches_x = (self.x // 8
                      == anderer.x // 8)
        gleiches_y = (self.y // 8
                      == anderer.y // 8)
        return gleiches_x and gleiches_y

class Geist(Spielfigur):
    def __init__(self, bild, x, y):
        super().__init__(bild, x, y, -2, 0, 15)
        self.alter = 0

    def bewegen(self):
        self.alter += 1
        self.dy = (1 if self.alter % 8 < 4
                   else -1)
        super().bewegen()

class Schild:
    def zeichnen(self):
        zm801.text(48, 16, "ES SPUKT!", 2)

hund = ["......#.", ".....###",
        "#....###", ".#######",
        ".######.", ".######.",
        ".#....#.", "#......#"]

option = Spielfigur(hund, 0, 60, 3, 0, 6)
geist = Geist(zm801.image("smiley"), 150, 58)
zm801.screen()
for bild in range(40):
    zm801.cls()
    option.bewegen()
    geist.bewegen()
    dinge = ([Schild()]
             + sorted([geist, option]))
    for ding in dinge:
        ding.zeichnen()
    zm801.show()
    if option == geist:
        print("Gefangen in Bild", bild)
        break
