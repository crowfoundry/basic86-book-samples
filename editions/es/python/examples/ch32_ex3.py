import zm801

class Figura:
    def __init__(self, imagen, x, y, dx, dy,
                 color):
        self.imagen = imagen
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.color = color

    def mover(self):
        self.x += self.dx
        self.y += self.dy

    def dibujar(self):
        zm801.load(self.imagen, self.x,
                   self.y, self.color)

    def __lt__(self, otro):
        return self.y < otro.y

    def __eq__(self, otro):
        misma_x = self.x // 8 == otro.x // 8
        misma_y = self.y // 8 == otro.y // 8
        return misma_x and misma_y

class Fantasma(Figura):
    def __init__(self, img, x, y):
        super().__init__(img, x, y, -2, 0, 15)
        self.edad = 0

    def mover(self):
        self.edad += 1
        self.dy = (1 if self.edad % 8 < 4
                   else -1)
        super().mover()

class Cartel:
    def dibujar(self):
        zm801.text(44, 16, "EMBRUJADO", 2)

perro = ["......#.", ".....###",
         "#....###", ".#######",
         ".######.", ".######.",
         ".#....#.", "#......#"]

option = Figura(perro, 0, 60, 3, 0, 6)
fantasma = Fantasma(zm801.image("smiley"),
                    150, 58)
zm801.screen()
for fotograma in range(40):
    zm801.cls()
    option.mover()
    fantasma.mover()
    cosas = [Cartel()] + sorted([fantasma,
                                 option])
    for cosa in cosas:
        cosa.dibujar()
    zm801.show()
    if option == fantasma:
        print("Atrapado en el fotograma",
              fotograma)
        break
