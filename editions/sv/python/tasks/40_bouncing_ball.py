# UPPGIFT: Den studsande bollen
# POÄNG: 15
# BOK: 32
# MÅL: Skriv en klass Boll (x, y, dx, dy, radie 4) med flytta() och rita().
# flytta() studsar mot kanterna på skärmen på 160 gånger 100: om nästa
# position skulle hamna utanför 4 till 155 på bredden eller 4 till 95
# nedåt, vänd det steget och räkna en studs. Börja vid (10, 10) med
# steget (3, 2). Visa 60 bildrutor: rensa, flytta, rita en vit ram runt
# skärmen och den orange bollen, show(). Skriv ut slutpositionen och
# antalet studsar.
# FÖRVÄNTAT:
# Efter 60 bildrutor: x = 118, y = 58, studsar: 2
# SLUT
# En studsande boll
import zm801


class Boll:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.radie = 4
        self.studsar = 0

    def flytta(self):
        # TODO: studsa mot kanterna och räkna det.
        self.x += self.dx
        self.y += self.dy

    def rita(self):
        zm801.circle(self.x, self.y, self.radie, 6, fill=True)


zm801.screen()
boll = Boll(10, 10, 3, 2)
for ruta in range(60):
    boll.flytta()
    boll.rita()
    zm801.show()
# TODO: rensa innan du ritar, lägg till den vita
# ramen, och skriv ut positionen och studsarna.
