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

    def __lt__(self, altro):
        return self.y < altro.y

    def __eq__(self, altro):
        stessa_x = self.x // 8 == altro.x // 8
        stessa_y = self.y // 8 == altro.y // 8
        return stessa_x and stessa_y

class Fantasma(Personaggio):
    def __init__(self, img, x, y):
        super().__init__(img, x, y, -2, 0, 15)
        self.eta = 0

    def muovi(self):
        self.eta += 1
        self.dy = 1 if self.eta % 8 < 4 else -1
        super().muovi()

class Cartello:
    def disegna(self):
        zm801.text(48, 16, "STREGATO!", 2)

cane = ["......#.", ".....###",
        "#....###", ".#######",
        ".######.", ".######.",
        ".#....#.", "#......#"]

option = Personaggio(cane, 0, 60, 3, 0, 6)
fantasma = Fantasma(zm801.image("smiley"),
                    150, 58)
zm801.screen()
for fotogramma in range(40):
    zm801.cls()
    option.muovi()
    fantasma.muovi()
    cose = [Cartello()] + sorted(
        [fantasma, option])
    for cosa in cose:
        cosa.disegna()
    zm801.show()
    if option == fantasma:
        print("Preso! Fotogramma", fotogramma)
        break
