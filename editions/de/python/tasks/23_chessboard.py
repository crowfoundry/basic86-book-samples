# AUFGABE: Das Schachbrett
# PUNKTE: 10
# BUCH: 19
# ZIEL: Zeichne ein Schachbrett aus 8 mal 8 Feldern zu 10 Pixeln, beginnend
# bei (40, 10), weiß, wo (reihe + spalte) % 2 == 0 ist, sonst schwarz,
# mit einem orangefarbenen Rahmen darum. Gib aus, wie viele weiße Felder
# du gezeichnet hast.
# ERWARTET:
# Weiße Felder: 32
# ENDE
# Ein Schachbrett
import zm801

zm801.screen()
weiss = 0
for reihe in range(8):
    # TODO: eine Schleife für die Spalten und ein
    # weißes Feld, wo (reihe + spalte) % 2 == 0.
    y = 10 + reihe * 10
    zm801.rect(40, y, 10, 10, 15, fill=True)
zm801.rect(39, 9, 82, 82, 6)
print("Weiße Felder:", weiss)
