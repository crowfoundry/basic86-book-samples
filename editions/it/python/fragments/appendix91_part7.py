class Personaggio:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def muovi(self):
        self.x += 1
    def __str__(self):
        return f"Sono a {self.x}, {self.y}"
    def __lt__(self, altro):  # < e sorted
        return self.y < altro.y

class Fantasma(Personaggio):  # è un Personaggio
    def muovi(self):
        super().muovi()    # muovi di Personaggio
        self.y += 1
