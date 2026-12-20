# Il Gioco della vita su una griglia 40 x 25.
import zm801

LARGHEZZA = 40
ALTEZZA = 25

griglia = [[False] * LARGHEZZA
           for y in range(ALTEZZA)]
# un aliante (striscia in giù a destra),
# un lampeggiatore e un blocco
inizio = [(3, 2), (4, 3), (2, 4), (3, 4),
          (4, 4), (31, 5), (32, 5), (33, 5),
          (7, 13), (8, 13), (7, 14), (8, 14)]
for x, y in inizio:
    griglia[y][x] = True


def vicini(griglia, x, y):
    """Le cellule vive intorno a (x, y); fuori
    dalla griglia ogni cellula è morta."""
    numero = 0
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            nx = x + dx
            ny = y + dy
            if dx == 0 and dy == 0:
                continue  # non se stessa
            if not 0 <= nx < LARGHEZZA:
                continue  # a sinistra o destra
            if not 0 <= ny < ALTEZZA:
                continue  # sopra o sotto
            if griglia[ny][nx]:
                numero += 1
    return numero


def passo(griglia):
    """La generazione dopo, griglia nuova."""
    nuova = []
    for y in range(ALTEZZA):
        riga = []
        for x in range(LARGHEZZA):
            n = vicini(griglia, x, y)
            viva = griglia[y][x]
            riga.append(n == 3 or
                        (viva and n == 2))
        nuova.append(riga)
    return nuova


def disegna(griglia):
    zm801.cls()
    for y in range(ALTEZZA):
        for x in range(LARGHEZZA):
            if griglia[y][x]:
                zm801.rect(x * 4, y * 4, 4, 4,
                           2, fill=True)
    zm801.rect(0, 0, 160, 100, 15)  # cornice
    zm801.show()


zm801.screen()
for generazione in range(41):
    if generazione > 0:
        griglia = passo(griglia)
    disegna(griglia)
    if generazione % 10 == 0:
        vive = sum(riga.count(True)
                   for riga in griglia)
        print(f"Generazione {generazione}:",
              f"{vive} vive")
