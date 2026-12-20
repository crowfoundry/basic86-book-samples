# AUFGABE: Der Wald
# PUNKTE: 10
# BUCH: 20
# ZIEL: Schreib baum_zeichnen(x, hoehe): einen orangefarbenen Stamm, 4 breit,
# vom Boden (y = 90) hoehe Pixel hinauf, und oben drauf einen grünen,
# ausgefüllten Kreis mit Radius 8. Pflanz fünf Bäume bei x = 20, 50, 80,
# 110 und 140 mit den Höhen 20, 30, 25, 35 und 15, dann gib aus, wie
# viele es sind.
# ERWARTET:
# 5 Bäume gepflanzt
# ENDE
# Edgars Wald
import zm801

zm801.screen()
# ein Baum, von Hand ausgeschrieben
zm801.rect(18, 70, 4, 20, 6, fill=True)
zm801.circle(20, 70, 8, 2, fill=True)
# TODO: Mach aus dem Baum baum_zeichnen(x, hoehe)
# und pflanz damit alle fünf Bäume.
print("1 Baum gepflanzt")
