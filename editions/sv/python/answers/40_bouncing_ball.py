# En boll som studsar runt skärmen.
import zm801


class Boll:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.radie = 4
        self.studsar = 0

    def flytta(self):
        # mitten håller sig från 4 till 155
        # på bredden och från 4 till 95 nedåt,
        # så hela bollen syns alltid
        if not 4 <= self.x + self.dx <= 155:
            self.dx = -self.dx  # vänd
            self.studsar += 1
        if not 4 <= self.y + self.dy <= 95:
            self.dy = -self.dy
            self.studsar += 1
        self.x += self.dx
        self.y += self.dy

    def rita(self):
        zm801.circle(self.x, self.y,
                     self.radie, 6, fill=True)


zm801.screen()
boll = Boll(10, 10, 3, 2)
for ruta in range(60):
    zm801.cls()  # rensa först, rita sedan
    boll.flytta()
    zm801.rect(0, 0, 160, 100, 15)
    boll.rita()
    zm801.show()

print(f"Efter 60 bildrutor: x = {boll.x},",
      f"y = {boll.y}, studsar: {boll.studsar}")
