# DÉFI: La balle qui rebondit
# POINTS: 15
# LIVRE: 32
# BUT: Écris une classe Balle (x, y, dx, dy, rayon 4) avec deplacer() et
# dessiner(). deplacer() rebondit sur les bords de l'écran de 160 sur
# 100 : si la position suivante sortait de 4 à 155 en largeur ou de 4 à
# 95 en hauteur, retourne ce pas et compte un rebond. Pars de (10, 10)
# avec le pas (3, 2). Montre 60 images : efface, déplace, dessine un
# cadre blanc autour de l'écran et la balle orange, show(). Affiche la
# position finale et le nombre de rebonds.
# ATTENDU:
# Après 60 images : x = 118, y = 58, rebonds : 2
# FIN
# Une balle qui rebondit
import zm801


class Balle:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.rayon = 4
        self.rebonds = 0

    def deplacer(self):
        # À FAIRE : rebondir sur les bords et le compter.
        self.x += self.dx
        self.y += self.dy

    def dessiner(self):
        zm801.circle(self.x, self.y, self.rayon, 6, fill=True)


zm801.screen()
balle = Balle(10, 10, 3, 2)
for tour in range(60):
    balle.deplacer()
    balle.dessiner()
    zm801.show()
# À FAIRE : efface avant de dessiner, ajoute le cadre blanc,
# et affiche la position et les rebonds.
