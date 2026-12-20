# A ball that bounces round the screen.
import zm801


class Ball:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.radius = 4
        self.bounces = 0

    def move(self):
        # the centre stays from 4 to 155 across
        # and from 4 to 95 down, so the whole
        # ball is always on the screen
        if not 4 <= self.x + self.dx <= 155:
            self.dx = -self.dx  # turn round
            self.bounces += 1
        if not 4 <= self.y + self.dy <= 95:
            self.dy = -self.dy
            self.bounces += 1
        self.x += self.dx
        self.y += self.dy

    def draw(self):
        zm801.circle(self.x, self.y,
                     self.radius, 6, fill=True)


zm801.screen()
ball = Ball(10, 10, 3, 2)
for frame in range(60):
    zm801.cls()  # clear first, then draw
    ball.move()
    zm801.rect(0, 0, 160, 100, 15)
    ball.draw()
    zm801.show()

print(f"After 60 frames: x = {ball.x},",
      f"y = {ball.y}, bounces: {ball.bounces}")
