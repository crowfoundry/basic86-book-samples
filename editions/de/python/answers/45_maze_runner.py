# Der Labyrinthläufer: von der Tür S zu
# Option B, durch Probieren und Zurückgehen.
import zm801

plan = ["#########",
        "#S..#...#",
        "#.#.#.#.#",
        "#.#...#.#",
        "#.#####.#",
        "#...#..B#",
        "#########"]
labyrinth = [list(reihe) for reihe in plan]


def loesen(x, y):
    """True, wenn B von (x, y) aus geht."""
    if labyrinth[y][x] == "B":
        return True
    if labyrinth[y][x] != ".":
        return False  # Wand, oder schon hier
    labyrinth[y][x] = "*"  # vorerst Weg
    # rechts und unten, dann links und oben
    if loesen(x + 1, y) or loesen(x, y + 1):
        return True
    if loesen(x - 1, y) or loesen(x, y - 1):
        return True
    labyrinth[y][x] = "."  # Sackgasse: zurück
    return False


# die Tür ist Boden, solange wir suchen
labyrinth[1][1] = "."
loesen(1, 1)
labyrinth[1][1] = "S"

schritte = 1  # der letzte Schritt auf B
for reihe in labyrinth:
    print("".join(reihe))
    schritte += reihe.count("*")
print("Schritte:", schritte)

zm801.screen()
farben = {"#": 15, "*": 6, "S": 6, "B": 2}
for y in range(len(labyrinth)):
    for x in range(len(labyrinth[y])):
        feld = labyrinth[y][x]
        if feld in farben:
            links = 35 + x * 10
            oben = 15 + y * 10
            farbe = farben[feld]
            zm801.rect(links, oben, 10, 10,
                       farbe, fill=True)
