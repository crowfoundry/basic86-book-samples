# AUFGABE: Der springende Ball
# PUNKTE: 15
# BUCH: 32
# ZIEL: Schreib eine Klasse Ball (x, y, dx, dy, Radius 4) mit bewegen() und
# zeichnen(). bewegen() prallt an den Rändern des Bildschirms (160 mal
# 100) ab: Wenn die nächste Position quer aus 4 bis 155 oder nach unten
# aus 4 bis 95 herausfiele, dreh diesen Schritt um und zähl einen
# Abpraller. Start bei (10, 10) mit Schritt (3, 2). Zeig 60 Bilder:
# leeren, bewegen, einen weißen Rahmen um den Bildschirm und den
# orangefarbenen Ball zeichnen, show(). Gib die Endposition und die Zahl
# der Abpraller aus.
# ERWARTET:
# Nach 60 Bildern: x = 118, y = 58, Abpraller: 2
# ENDE
# Ein springender Ball
import zm801


class Ball:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.radius = 4
        self.abpraller = 0

    def bewegen(self):
        # TODO: an den Rändern abprallen und zählen.
        self.x += self.dx
        self.y += self.dy

    def zeichnen(self):
        zm801.circle(self.x, self.y,
                     self.radius, 6, fill=True)


zm801.screen()
ball = Ball(10, 10, 3, 2)
for bild in range(60):
    ball.bewegen()
    ball.zeichnen()
    zm801.show()
# TODO: vor dem Zeichnen leeren, den weißen Rahmen
# dazu, und Position und Abpraller ausgeben.
