# UPPGIFT: Stickdiagrammet
# POÄNG: 15
# BOK: 17
# MÅL: Skriv ut Pias rombdiagram på 9 gånger 9 i en ram. En ruta är # när
# dess avstånd från mitten (rader plus kolumner) är exakt 4, eller när
# den är själva mitten; annars är den en punkt.
# FÖRVÄNTAT:
# +---------+
# |....#....|
# |...#.#...|
# |..#...#..|
# |.#.....#.|
# |#...#...#|
# |.#.....#.|
# |..#...#..|
# |...#.#...|
# |....#....|
# +---------+
# SLUT
# Pias rombdiagram
print("+" + "-" * 9 + "+")
for rad in range(9):
    textrad = "|"
    for kolumn in range(9):
        # TODO: # eller . för den här rutan.
        textrad = textrad + "."
    print(textrad + "|")
print("+" + "-" * 9 + "+")
