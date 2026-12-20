# DÉFI: Tracer une courbe
# POINTS: 15
# LIVRE: 19
# BUT: Dessine des axes blancs le long de y = 90 et de x = 80, puis la courbe
# y = 90 - (x - 80) ** 2 // 80 en vert et la droite y = 90 - x // 2 en
# orange, un pixel par x. Affiche où elles se croisent sur l'écran.
# ATTENDU:
# Elles se croisent en (40, 70)
# FIN
# Une courbe et une droite
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)
zm801.line(80, 0, 80, 99, 15)
for x in range(160):
    courbe = 90 - (x - 80) ** 2 // 80
    zm801.plot(x, courbe, 2)
    # À FAIRE : la droite en orange, et
    # retiens où les deux se croisent.
print("Elles se croisent en (?, ?)")
