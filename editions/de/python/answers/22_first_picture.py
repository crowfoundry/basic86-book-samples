# Ein Haus mit Dach, Sonne und Schild.
import zm801

zm801.screen()  # 160 x 100, ganz schwarz
# y wächst nach unten: Der Boden ist unten,
# also hat er ein großes y
zm801.rect(0, 80, 160, 20, 2, fill=True)
zm801.rect(55, 50, 40, 30, 15, fill=True)
# das Dach: zwei Linien, die sich bei
# (75, 30) treffen
zm801.line(55, 50, 75, 30, 6)
zm801.line(75, 30, 95, 50, 6)
zm801.circle(130, 20, 10, 6, fill=True)
zm801.text(59, 62, "HAUS", 0)
print("Bild fertig.")
