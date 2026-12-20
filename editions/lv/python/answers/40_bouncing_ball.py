# Bumba, kas lēkā pa ekrānu.
import zm801


class Bumba:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.radiuss = 4
        self.atlecieni = 0

    def kusteties(self):
        # centrs paliek no 4 līdz 155 platumā
        # un no 4 līdz 95 uz leju, tāpēc visa
        # bumba vienmēr ir uz ekrāna
        if not 4 <= self.x + self.dx <= 155:
            self.dx = -self.dx  # apgriežas
            self.atlecieni += 1
        if not 4 <= self.y + self.dy <= 95:
            self.dy = -self.dy
            self.atlecieni += 1
        self.x += self.dx
        self.y += self.dy

    def zimet(self):
        zm801.circle(self.x, self.y,
                     self.radiuss, 6,
                     fill=True)


zm801.screen()
bumba = Bumba(10, 10, 3, 2)
for kadrs in range(60):
    zm801.cls()  # vispirms notīri, tad zīmē
    bumba.kusteties()
    zm801.rect(0, 0, 160, 100, 15)
    bumba.zimet()
    zm801.show()

print(f"Pēc 60 kadriem: x = {bumba.x},",
      f"y = {bumba.y},",
      f"atlecieni: {bumba.atlecieni}")
