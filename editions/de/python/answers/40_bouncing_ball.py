# Ein Ball, der über den Bildschirm springt.
import zm801


class Ball:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.radius = 4
        self.abpraller = 0

    def bewegen(self):
        # die Mitte bleibt quer zwischen 4 und
        # 155 und nach unten zwischen 4 und 95,
        # also ist der Ball immer ganz zu sehen
        if not 4 <= self.x + self.dx <= 155:
            self.dx = -self.dx  # umdrehen
            self.abpraller += 1
        if not 4 <= self.y + self.dy <= 95:
            self.dy = -self.dy
            self.abpraller += 1
        self.x += self.dx
        self.y += self.dy

    def zeichnen(self):
        zm801.circle(self.x, self.y,
                     self.radius, 6, fill=True)


zm801.screen()
ball = Ball(10, 10, 3, 2)
for bild in range(60):
    zm801.cls()  # erst leeren, dann zeichnen
    ball.bewegen()
    zm801.rect(0, 0, 160, 100, 15)
    ball.zeichnen()
    zm801.show()

print(f"Nach 60 Bildern: x = {ball.x},",
      f"y = {ball.y},",
      f"Abpraller: {ball.abpraller}")
