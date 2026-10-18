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

    def __lt__(self, other):
        return self.y < other.y

    def __eq__(self, other):
        same_x = self.x // 8 == other.x // 8
        same_y = self.y // 8 == other.y // 8
        return same_x and same_y

class Ghost(Sprite):
    def __init__(self, pic, x, y):
        super().__init__(pic, x, y, -2, 0, 15)
        self.age = 0

    def move(self):
        self.age += 1
        self.dy = 1 if self.age % 8 < 4 else -1
        super().move()

class Sign:
    def draw(self):
        zm801.text(48, 16, "HAUNTED!", 2)

dog = ["......#.", ".....###",
       "#....###", ".#######",
       ".######.", ".######.",
       ".#....#.", "#......#"]

option = Sprite(dog, 0, 60, 3, 0, 6)
ghost = Ghost(zm801.image("smiley"), 150, 58)
zm801.screen()
for frame in range(40):
    zm801.cls()
    option.move()
    ghost.move()
    things = [Sign()] + sorted([ghost, option])
    for thing in things:
        thing.draw()
    zm801.show()
    if option == ghost:
        print("Caught in frame", frame)
        break
