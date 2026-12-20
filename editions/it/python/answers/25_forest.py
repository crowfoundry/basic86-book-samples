# Il bosco di Edgar: una funzione, 5 alberi.
import zm801


def disegna_albero(x, altezza):
    """Tronco arancione, chioma verde."""
    cima = 90 - altezza  # y cresce in giù
    zm801.rect(x - 2, cima, 4, altezza, 6,
               fill=True)
    zm801.circle(x, cima, 8, 2, fill=True)


zm801.screen()
disegna_albero(20, 20)
disegna_albero(50, 30)
disegna_albero(80, 25)
disegna_albero(110, 35)
disegna_albero(140, 15)
print("5 alberi piantati")
