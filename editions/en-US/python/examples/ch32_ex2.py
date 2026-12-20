import zm801

class Sprite:
    def __init__(self, picture, x, y, dx, dy,
                 colour):
        self.picture = picture
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.colour = colour

    def move(self):
        self.x += self.dx
        self.y += self.dy

    def draw(self):
        zm801.load(self.picture, self.x,
                   self.y, self.colour)

heart = zm801.image("heart")
sprites = [Sprite(heart, 0, 0, 4, 2, 6),
           Sprite(heart, 150, 0, -3, 2, 2),
           Sprite(heart, 76, 92, 0, -2, 15)]
zm801.screen()
for frame in range(25):
    zm801.cls()
    for s in sprites:
        s.move()
        s.draw()
    zm801.show()
