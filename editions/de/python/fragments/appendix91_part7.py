class Spielfigur:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def bewegen(self):
        self.x += 1
    def __str__(self):
        return f"Figur bei {self.x}, {self.y}"
    def __lt__(self, anderer):  # < und sorted
        return self.y < anderer.y

class Geist(Spielfigur):   # ist eine Spielfigur
    def bewegen(self):
        super().bewegen()  # das der Spielfigur
        self.y += 1
