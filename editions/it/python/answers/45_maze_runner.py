# Fuga dal labirinto: dalla porta S a Option
# B, provando e tornando sui propri passi.
import zm801

pianta = ["#########",
          "#S..#...#",
          "#.#.#.#.#",
          "#.#...#.#",
          "#.#####.#",
          "#...#..B#",
          "#########"]
labirinto = [list(riga) for riga in pianta]


def risolvi(x, y):
    """True se da (x, y) si arriva a B."""
    if labirinto[y][x] == "B":
        return True
    if labirinto[y][x] != ".":
        return False  # un muro, o già passato
    labirinto[y][x] = "*"  # sul percorso
    # prova destra e giù, poi sinistra e su
    if risolvi(x + 1, y) or risolvi(x, y + 1):
        return True
    if risolvi(x - 1, y) or risolvi(x, y - 1):
        return True
    labirinto[y][x] = "."  # vicolo cieco
    return False


# mentre si cerca, la porta è pavimento
labirinto[1][1] = "."
risolvi(1, 1)
labirinto[1][1] = "S"

passi = 1  # l'ultimo passo su B
for riga in labirinto:
    print("".join(riga))
    passi += riga.count("*")
print("Passi:", passi)

zm801.screen()
colori = {"#": 15, "*": 6, "S": 6, "B": 2}
for y in range(len(labirinto)):
    for x in range(len(labirinto[y])):
        cella = labirinto[y][x]
        if cella in colori:
            sinistra = 35 + x * 10
            alto = 15 + y * 10
            colore = colori[cella]
            zm801.rect(sinistra, alto, 10, 10,
                       colore, fill=True)
