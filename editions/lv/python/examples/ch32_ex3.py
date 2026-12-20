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

    def __lt__(self, other):
        return self.y < other.y

    def __eq__(self, other):
        vienads_x = self.x // 8 == other.x // 8
        vienads_y = self.y // 8 == other.y // 8
        return vienads_x and vienads_y

class Spoks(Tels):
    def __init__(self, att, x, y):
        super().__init__(att, x, y, -2, 0, 15)
        self.vecums = 0

    def kusteties(self):
        self.vecums += 1
        if self.vecums % 8 < 4:
            self.dy = 1
        else:
            self.dy = -1
        super().kusteties()

class Uzraksts:
    def zimet(self):
        zm801.text(56, 16, "SPOKI!", 2)

suns = ["......#.", ".....###",
        "#....###", ".#######",
        ".######.", ".######.",
        ".#....#.", "#......#"]

opcija = Tels(suns, 0, 60, 3, 0, 6)
spoks = Spoks(zm801.image("smiley"), 150, 58)
zm801.screen()
for kadrs in range(40):
    zm801.cls()
    opcija.kusteties()
    spoks.kusteties()
    lietas = ([Uzraksts()]
              + sorted([spoks, opcija]))
    for lieta in lietas:
        lieta.zimet()
    zm801.show()
    if opcija == spoks:
        print("Noķerts kadrā", kadrs)
        break
