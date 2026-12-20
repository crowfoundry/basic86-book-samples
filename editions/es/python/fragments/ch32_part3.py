class Pelota(Figura):
    def mover(self):
        if not 0 <= self.x + self.dx <= 152:
            self.dx = -self.dx
        if not 0 <= self.y + self.dy <= 92:
            self.dy = -self.dy
        super().mover()
