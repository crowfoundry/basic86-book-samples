class Lutin:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def deplacer(self):
        self.x += 1
    def __str__(self):
        return f"Lutin en {self.x}, {self.y}"
    def __lt__(self, autre):  # < et sorted
        return self.y < autre.y

class Fantome(Lutin):      # est un Lutin
    def deplacer(self):
        super().deplacer() # celui du Lutin
        self.y += 1
