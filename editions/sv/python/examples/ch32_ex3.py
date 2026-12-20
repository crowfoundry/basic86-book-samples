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

    def __lt__(self, annan):
        return self.y < annan.y

    def __eq__(self, annan):
        samma_x = self.x // 8 == annan.x // 8
        samma_y = self.y // 8 == annan.y // 8
        return samma_x and samma_y

class Spoke(Spelfigur):
    def __init__(self, bild, x, y):
        super().__init__(bild, x, y, -2, 0, 15)
        self.tid = 0

    def flytta(self):
        self.tid += 1
        self.dy = 1 if self.tid % 8 < 4 else -1
        super().flytta()

class Skylt:
    def rita(self):
        zm801.text(48, 16, "SPÖKHUS!", 2)

hund = ["......#.", ".....###",
        "#....###", ".#######",
        ".######.", ".######.",
        ".#....#.", "#......#"]

option = Spelfigur(hund, 0, 60, 3, 0, 6)
spoke = Spoke(zm801.image("smiley"), 150, 58)
zm801.screen()
for ruta in range(40):
    zm801.cls()
    option.flytta()
    spoke.flytta()
    saker = [Skylt()] + sorted([spoke, option])
    for sak in saker:
        sak.rita()
    zm801.show()
    if option == spoke:
        print("Fångat i bildruta", ruta)
        break
