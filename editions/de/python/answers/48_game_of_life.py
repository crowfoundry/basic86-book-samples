# Das Spiel des Lebens auf 40 x 25 Feldern.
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
    """Lebende Zellen um (x, y); außerhalb des
    Rasters ist jede Zelle tot."""
    anzahl = 0
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            nx = x + dx
            ny = y + dy
            if dx == 0 and dy == 0:
                continue  # nicht sie selbst
            if not 0 <= nx < BREITE:
                continue  # links oder rechts
            if not 0 <= ny < HOEHE:
                continue  # oben oder unten
            if raster[ny][nx]:
                anzahl += 1
    return anzahl


def schritt(raster):
    """Die nächste Generation, neues Raster."""
    neu = []
    for y in range(HOEHE):
        reihe = []
        for x in range(BREITE):
            n = nachbarn(raster, x, y)
            lebt = raster[y][x]
            reihe.append(n == 3 or
                         (lebt and n == 2))
        neu.append(reihe)
    return neu


def zeichnen(raster):
    zm801.cls()
    for y in range(HOEHE):
        for x in range(BREITE):
            if raster[y][x]:
                zm801.rect(x * 4, y * 4, 4, 4,
                           2, fill=True)
    zm801.rect(0, 0, 160, 100, 15)  # Rahmen
    zm801.show()


zm801.screen()
for generation in range(41):
    if generation > 0:
        raster = schritt(raster)
    zeichnen(raster)
    if generation % 10 == 0:
        lebendig = sum(reihe.count(True)
                       for reihe in raster)
        print(f"Generation {generation}:",
              f"{lebendig} lebendig")
