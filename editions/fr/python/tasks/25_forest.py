# DÉFI: La forêt
# POINTS: 10
# LIVRE: 20
# BUT: Écris dessiner_arbre(x, hauteur) : un tronc orange de 4 de large qui
# monte du sol (y = 90) sur hauteur pixels, et un cercle vert rempli de
# rayon 8 au sommet. Plante cinq arbres en x = 20, 50, 80, 110 et 140,
# de hauteurs 20, 30, 25, 35 et 15, puis affiche combien.
# ATTENDU:
# 5 arbres plantés
# FIN
# La forêt d'Edgar
import zm801

zm801.screen()
# un arbre, écrit à la main
zm801.rect(18, 70, 4, 20, 6, fill=True)
zm801.circle(20, 70, 8, 2, fill=True)
# À FAIRE : transforme l'arbre en dessiner_arbre(x, hauteur)
# et plante les cinq arbres avec.
print("1 arbre planté")
