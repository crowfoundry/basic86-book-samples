# Dzīves spēle režģī 40 x 25.
import zm801

PLATUMS = 40
AUGSTUMS = 25

rezgis = [[False] * PLATUMS
          for y in range(AUGSTUMS)]
# planieris (tas rāpo uz leju un pa labi),
# mirgotājs un bloks
sakums = [(3, 2), (4, 3), (2, 4), (3, 4),
          (4, 4), (31, 5), (32, 5), (33, 5),
          (7, 13), (8, 13), (7, 14), (8, 14)]
for x, y in sakums:
    rezgis[y][x] = True


def kaimini(rezgis, x, y):
    """Dzīvās šūnas ap (x, y); ārpus režģa
    visas šūnas ir mirušas."""
    skaits = 0
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            nx = x + dx
            ny = y + dy
            if dx == 0 and dy == 0:
                continue  # ne pati šūna
            if not 0 <= nx < PLATUMS:
                continue  # sānos ārā
            if not 0 <= ny < AUGSTUMS:
                continue  # augšā vai apakšā
            if rezgis[ny][nx]:
                skaits += 1
    return skaits


def solis(rezgis):
    """Nākamā paaudze kā jauns režģis."""
    jauns = []
    for y in range(AUGSTUMS):
        rinda = []
        for x in range(PLATUMS):
            n = kaimini(rezgis, x, y)
            dzivs = rezgis[y][x]
            rinda.append(n == 3 or
                         (dzivs and n == 2))
        jauns.append(rinda)
    return jauns


def zimet(rezgis):
    zm801.cls()
    for y in range(AUGSTUMS):
        for x in range(PLATUMS):
            if rezgis[y][x]:
                zm801.rect(x * 4, y * 4, 4, 4,
                           2, fill=True)
    zm801.rect(0, 0, 160, 100, 15)  # rāmis
    zm801.show()


zm801.screen()
for paaudze in range(41):
    if paaudze > 0:
        rezgis = solis(rezgis)
    zimet(rezgis)
    if paaudze % 10 == 0:
        dzivas = sum(rinda.count(True)
                     for rinda in rezgis)
        print(f"{paaudze}. paaudze:",
              f"{dzivas} dzīvas")
