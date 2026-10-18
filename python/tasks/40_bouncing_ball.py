# TASK: Bouncing ball
# POINTS: 15
# BOOK: 32
# GOAL: Write a class Ball (x, y, dx, dy, radius 4) with move() and draw().
# move() bounces off the edges of the 160 by 100 screen: if the next
# position would leave 4 to 155 across or 4 to 95 down, reverse that
# step and count a bounce. Start at (10, 10) with step (3, 2). Show 60
# frames: clear, move, draw a white frame round the screen and the
# orange ball, show(). Print the final position and the number of
# bounces.
# EXPECT:
# After 60 frames: x = 118, y = 58, bounces: 2
# END
# A bouncing ball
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
        # TODO: bounce off the edges and count it.
        self.x += self.dx
        self.y += self.dy

    def draw(self):
        zm801.circle(self.x, self.y, self.radius, 6, fill=True)


zm801.screen()
ball = Ball(10, 10, 3, 2)
for frame in range(60):
    ball.move()
    ball.draw()
    zm801.show()
# TODO: clear before drawing, add the white frame,
# and print the position and the bounces.
