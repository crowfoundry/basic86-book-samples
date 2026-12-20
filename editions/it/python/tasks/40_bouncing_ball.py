# MISSIONE: La palla che rimbalza
# PUNTI: 15
# LIBRO: 32
# OBIETTIVO: Scrivi una classe Palla (x, y, dx, dy, raggio 4) con muovi() e
# disegna(). muovi() rimbalza sui bordi dello schermo 160 per 100: se la
# posizione successiva uscirebbe da 4-155 in larghezza o da 4-95 in
# altezza, inverti quel passo e conta un rimbalzo. Parti da (10, 10) con
# passo (3, 2). Mostra 60 fotogrammi: pulisci, muovi, disegna una
# cornice bianca intorno allo schermo e la palla arancione, show().
# Stampa la posizione finale e il numero di rimbalzi.
# ATTESO:
# Dopo 60 fotogrammi: x = 118, y = 58, rimbalzi: 2
# FINE
# Una palla che rimbalza
import zm801


class Palla:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.raggio = 4
        self.rimbalzi = 0

    def muovi(self):
        # TODO: rimbalza sui bordi e conta.
        self.x += self.dx
        self.y += self.dy

    def disegna(self):
        zm801.circle(self.x, self.y, self.raggio, 6, fill=True)


zm801.screen()
palla = Palla(10, 10, 3, 2)
for fotogramma in range(60):
    palla.muovi()
    palla.disegna()
    zm801.show()
# TODO: pulisci prima di disegnare, aggiungi la
# cornice bianca, e stampa la posizione e i
# rimbalzi.
