class Spelfigur:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def flytta(self):
        self.x += 1
    def __str__(self):
        return f"Figur vid {self.x}, {self.y}"
    def __lt__(self, annan):  # < och sorted
        return self.y < annan.y

class Spoke(Spelfigur):    # är en Spelfigur
    def flytta(self):
        super().flytta()   # Spelfigurens flytta
        self.y += 1
