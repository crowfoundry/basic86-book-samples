# AUFGABE: Das erste Bild
# PUNKTE: 10
# BUCH: 18
# ZIEL: Zeichne ein Haus: grüner Boden, ein weißes Haus, ein orangefarbenes
# Dach, eine orangefarbene Sonne und das Wort HAUS. Gib am Ende Bild
# fertig. aus.
# ERWARTET:
# Bild fertig.
# ENDE
# Ein Haus mit Sonne
import zm801

zm801.screen()
zm801.rect(0, 80, 160, 20, 2, fill=True)
zm801.rect(55, 50, 40, 30, 15, fill=True)
# TODO: das Dach, von (55, 50) hinauf zu (75, 30)
# und hinunter zu (95, 50); die Sonne bei
# (130, 20) mit Radius 10; HAUS bei (59, 62) in
# Schwarz.
