# La forêt d'Edgar : une fonction, cinq
# arbres.
import zm801


def dessiner_arbre(x, hauteur):
    """Un tronc orange, une couronne verte."""
    sommet = 90 - hauteur  # y vers le bas
    zm801.rect(x - 2, sommet, 4, hauteur, 6,
               fill=True)
    zm801.circle(x, sommet, 8, 2, fill=True)


zm801.screen()
dessiner_arbre(20, 20)
dessiner_arbre(50, 30)
dessiner_arbre(80, 25)
dessiner_arbre(110, 35)
dessiner_arbre(140, 15)
print("5 arbres plantés")
