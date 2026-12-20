# Una palla che rimbalza per lo schermo.
import zm801


class Palla:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.raggio = 4
        self.rimbalzi = 0

    def muovi(self):
        # il centro resta fra 4 e 155 in largo
        # e fra 4 e 95 in alto, così tutta la
        # palla è sempre sullo schermo
        if not 4 <= self.x + self.dx <= 155:
            self.dx = -self.dx  # si gira
            self.rimbalzi += 1
        if not 4 <= self.y + self.dy <= 95:
            self.dy = -self.dy
            self.rimbalzi += 1
        self.x += self.dx
        self.y += self.dy

    def disegna(self):
        zm801.circle(self.x, self.y,
                     self.raggio, 6, fill=True)


zm801.screen()
palla = Palla(10, 10, 3, 2)
for fotogramma in range(60):
    zm801.cls()  # prima pulisci, poi disegna
    palla.muovi()
    zm801.rect(0, 0, 160, 100, 15)
    palla.disegna()
    zm801.show()

print(f"Dopo 60 fotogrammi: x = {palla.x},",
      f"y = {palla.y},",
      f"rimbalzi: {palla.rimbalzi}")
