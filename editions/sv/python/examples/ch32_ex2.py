import zm801

class Spelfigur:
    def __init__(self, bild, x, y, dx, dy,
                 farg):
        self.bild = bild
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.farg = farg

    def flytta(self):
        self.x += self.dx
        self.y += self.dy

    def rita(self):
        zm801.load(self.bild, self.x,
                   self.y, self.farg)

hjarta = zm801.image("heart")
figurer = [
    Spelfigur(hjarta, 0, 0, 4, 2, 6),
    Spelfigur(hjarta, 150, 0, -3, 2, 2),
    Spelfigur(hjarta, 76, 92, 0, -2, 15)]
zm801.screen()
for ruta in range(25):
    zm801.cls()
    for s in figurer:
        s.flytta()
        s.rita()
    zm801.show()
