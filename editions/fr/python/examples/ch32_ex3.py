import zm801

class Lutin:
    def __init__(self, dessin, x, y, dx, dy,
                 couleur):
        self.dessin = dessin
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.couleur = couleur

    def deplacer(self):
        self.x += self.dx
        self.y += self.dy

    def dessiner(self):
        zm801.load(self.dessin, self.x,
                   self.y, self.couleur)

    def __lt__(self, autre):
        return self.y < autre.y

    def __eq__(self, autre):
        meme_x = self.x // 8 == autre.x // 8
        meme_y = self.y // 8 == autre.y // 8
        return meme_x and meme_y

class Fantome(Lutin):
    def __init__(self, img, x, y):
        super().__init__(img, x, y, -2, 0, 15)
        self.age = 0

    def deplacer(self):
        self.age += 1
        self.dy = 1 if self.age % 8 < 4 else -1
        super().deplacer()

class Panneau:
    def dessiner(self):
        zm801.text(52, 16, "HANTÉ !", 2)

chien = ["......#.", ".....###",
         "#....###", ".#######",
         ".######.", ".######.",
         ".#....#.", "#......#"]

option = Lutin(chien, 0, 60, 3, 0, 6)
fantome = Fantome(zm801.image("smiley"),
                  150, 58)
zm801.screen()
for tour in range(40):
    zm801.cls()
    option.deplacer()
    fantome.deplacer()
    tri = sorted([fantome, option])
    for chose in [Panneau()] + tri:
        chose.dessiner()
    zm801.show()
    if option == fantome:
        print("Attrapé au tour", tour)
        break
