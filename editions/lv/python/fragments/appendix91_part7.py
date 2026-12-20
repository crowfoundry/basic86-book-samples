class Tels:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def kusteties(self):
        self.x += 1
    def __str__(self):
        return f"Tēls pie {self.x}, {self.y}"
    def __lt__(self, other):  # < un sorted
        return self.y < other.y

class Spoks(Tels):         # ir Tēls
    def kusteties(self):
        super().kusteties()  # Tēla kusteties
        self.y += 1
