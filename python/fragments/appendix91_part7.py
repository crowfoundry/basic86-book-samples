class Sprite:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def move(self):
        self.x += 1
    def __str__(self):
        return f"Sprite at {self.x}, {self.y}"
    def __lt__(self, other):  # < and sorted
        return self.y < other.y

class Ghost(Sprite):       # is a Sprite
    def move(self):
        super().move()     # Sprite's move
        self.y += 1
