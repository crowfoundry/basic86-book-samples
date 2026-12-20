class Figura:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def mover(self):
        self.x += 1
    def __str__(self):
        return f"Figura en {self.x}, {self.y}"
    def __lt__(self, other):  # < y sorted
        return self.y < other.y

class Fantasma(Figura):    # es una Figura
    def mover(self):
        super().mover()    # el mover de Figura
        self.y += 1
