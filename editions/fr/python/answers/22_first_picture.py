# Une maison avec un toit, un soleil et un
# écriteau.
import zm801

zm801.screen()  # 160 x 100, tout noir
# y grandit vers le bas : l'herbe est en bas,
# donc elle a un grand y
zm801.rect(0, 80, 160, 20, 2, fill=True)
zm801.rect(49, 50, 52, 30, 15, fill=True)
# le toit : deux lignes qui se rejoignent
# en (75, 30)
zm801.line(49, 50, 75, 30, 6)
zm801.line(75, 30, 101, 50, 6)
zm801.circle(130, 20, 10, 6, fill=True)
zm801.text(51, 62, "MAISON", 0)
print("Dessin terminé.")
