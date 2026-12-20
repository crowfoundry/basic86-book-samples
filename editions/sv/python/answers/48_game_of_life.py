# Livets spel på ett rutnät på 40 x 25.
import zm801

BREDD = 40
HOJD = 25

rutnat = [[False] * BREDD for y in range(HOJD)]
# en glidare (den kryper nedåt och åt höger),
# en blinkare och ett block
start = [(3, 2), (4, 3), (2, 4), (3, 4),
         (4, 4), (31, 5), (32, 5), (33, 5),
         (7, 13), (8, 13), (7, 14), (8, 14)]
for x, y in start:
    rutnat[y][x] = True


def grannar(rutnat, x, y):
    """Levande celler runt (x, y); utanför
    rutnätet är varje cell död."""
    antal = 0
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            nx = x + dx
            ny = y + dy
            if dx == 0 and dy == 0:
                continue  # inte cellen själv
            if not 0 <= nx < BREDD:
                continue  # till vänster/höger
            if not 0 <= ny < HOJD:
                continue  # ovanför eller under
            if rutnat[ny][nx]:
                antal += 1
    return antal


def steg(rutnat):
    """Nästa generation, ett nytt rutnät."""
    ny = []
    for y in range(HOJD):
        rad = []
        for x in range(BREDD):
            n = grannar(rutnat, x, y)
            lever = rutnat[y][x]
            rad.append(n == 3 or
                       (lever and n == 2))
        ny.append(rad)
    return ny


def rita(rutnat):
    zm801.cls()
    for y in range(HOJD):
        for x in range(BREDD):
            if rutnat[y][x]:
                zm801.rect(x * 4, y * 4, 4, 4,
                           2, fill=True)
    zm801.rect(0, 0, 160, 100, 15)  # ramen
    zm801.show()


zm801.screen()
for generation in range(41):
    if generation > 0:
        rutnat = steg(rutnat)
    rita(rutnat)
    if generation % 10 == 0:
        levande = sum(rad.count(True)
                      for rad in rutnat)
        print(f"Generation {generation}:",
              f"{levande} levande")
