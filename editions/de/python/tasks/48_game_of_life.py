# AUFGABE: Das Spiel des Lebens
# PUNKTE: 20
# BUCH: 40
# ZIEL: Starte auf einem Raster von 40 mal 25 Zellen (je 4 mal 4 Pixel) mit
# dem Gleiter, dem Blinker und dem Block aus dem Startprogramm. In jeder
# Generation lebt eine lebende Zelle mit 2 oder 3 lebenden Nachbarn
# weiter, eine tote Zelle mit genau 3 wird geboren, und alles andere
# stirbt oder bleibt tot (Zellen außerhalb des Rasters sind tot). Zeig
# die Generationen 0 bis 40 als Bilder (grüne Zellen, weißer Rahmen um
# den Bildschirm) und gib alle 10 Generationen die Zahl der lebenden
# Zellen aus.
# ERWARTET:
# Generation 0: 12 lebendig
# Generation 10: 12 lebendig
# Generation 20: 12 lebendig
# Generation 30: 14 lebendig
# Generation 40: 7 lebendig
# ENDE
# Das Spiel des Lebens
import zm801

BREITE = 40
HOEHE = 25

raster = [[False] * BREITE
          for y in range(HOEHE)]
# ein Gleiter (er krabbelt nach rechts unten),
# ein Blinker und ein Block
start = [(3, 2), (4, 3), (2, 4), (3, 4),
         (4, 4), (31, 5), (32, 5), (33, 5),
         (7, 13), (8, 13), (7, 14), (8, 14)]
for x, y in start:
    raster[y][x] = True


def nachbarn(raster, x, y):
    """Lebende Zellen um (x, y)."""
    # TODO: die acht Zellen ringsum zählen und die
    # außerhalb des Rasters überspringen.
    return 0


def schritt(raster):
    """Die nächste Generation, neues Raster."""
    # TODO: nach den drei Regeln ein neues Raster
    # bauen.
    return raster


zm801.screen()
for generation in range(41):
    if generation > 0:
        raster = schritt(raster)
    # TODO: die Zellen und den Rahmen zeichnen,
    # show().
    if generation % 10 == 0:
        lebendig = sum(reihe.count(True)
                       for reihe in raster)
        print(f"Generation {generation}:",
              f"{lebendig} lebendig")
