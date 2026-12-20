# Edgars Wald: eine Funktion, fünf Bäume.
import zm801


def baum_zeichnen(x, hoehe):
    """Orange Stamm, grüne Krone."""
    oben = 90 - hoehe  # y wächst nach unten
    zm801.rect(x - 2, oben, 4, hoehe, 6,
               fill=True)
    zm801.circle(x, oben, 8, 2, fill=True)


zm801.screen()
baum_zeichnen(20, 20)
baum_zeichnen(50, 30)
baum_zeichnen(80, 25)
baum_zeichnen(110, 35)
baum_zeichnen(140, 15)
print("5 Bäume gepflanzt")
