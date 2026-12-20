import zm801

class Tels:
    def __init__(self, attels, x, y, dx, dy,
                 krasa):
        self.attels = attels
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.krasa = krasa

    def kusteties(self):
        self.x += self.dx
        self.y += self.dy

    def zimet(self):
        zm801.load(self.attels, self.x,
                   self.y, self.krasa)

sirds = zm801.image("heart")
teli = [Tels(sirds, 0, 0, 4, 2, 6),
        Tels(sirds, 150, 0, -3, 2, 2),
        Tels(sirds, 76, 92, 0, -2, 15)]
zm801.screen()
for kadrs in range(25):
    zm801.cls()
    for t in teli:
        t.kusteties()
        t.zimet()
    zm801.show()
