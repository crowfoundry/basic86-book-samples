# Il lettore di cifre: confronta ogni macchia
# con i dieci modelli puliti. Vince il modello
# con meno pixel diversi.
import zm801

macchie = [
    ["...###..", ".##..##.", ".....##.",
     "...###..", ".....##.", ".##..##.",
     "..####..", "......#."],
    ["..#####.", ".....##.", "....##..",
     "#..##...", "..##....", "..##....",
     "..#.....", "..#....."],
    ["..####..", "###..##.", ".##..##.",
     "...###..", ".##..##.", ".##..#..",
     "..####.#", ".#......"],
]


def differenze(a, b):
    """Quanti pixel di a e b sono diversi."""
    numero = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                numero += 1
    return numero


def disegna(immagine, sinistra, alto, colore):
    """Disegna, 6 pixel per quadretto."""
    for y in range(8):
        for x in range(8):
            if immagine[y][x] == "#":
                zm801.rect(sinistra + x * 6,
                           alto + y * 6,
                           6, 6, colore,
                           fill=True)


scaffale = ""
for i, macchia in enumerate(macchie):
    migliore = 0
    meno = 64  # il massimo possibile
    for cifra in range(10):
        pulita = zm801.image(f"digit{cifra}")
        d = differenze(macchia, pulita)
        if d < meno:
            migliore = cifra
            meno = d
    print(f"Macchia {i + 1}: è un {migliore}",
          f"({meno} pixel diversi)")
    scaffale = scaffale + str(migliore)
print("Scaffale", scaffale)

# l'ultima macchia accanto al modello migliore
zm801.screen()
disegna(macchie[-1], 24, 26, 15)
modello = zm801.image(f"digit{migliore}")
disegna(modello, 88, 26, 2)
