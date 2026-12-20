# Der Ziffernleser: Vergleich jeden Klecks mit
# den zehn sauberen Vorlagen. Die Vorlage mit
# den wenigsten anderen Pixeln gewinnt.
import zm801

kleckse = [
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


def unterschiede(a, b):
    """Wie viele Pixel in a und b abweichen."""
    anzahl = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                anzahl += 1
    return anzahl


def zeichnen(bild, links, oben, farbe):
    """Zeichnet ein Bild, 6 Pixel pro Feld."""
    for y in range(8):
        for x in range(8):
            if bild[y][x] == "#":
                zm801.rect(links + x * 6,
                           oben + y * 6,
                           6, 6, farbe,
                           fill=True)


regal = ""
for i, klecks in enumerate(kleckse):
    beste = 0
    wenigste = 64  # mehr geht nie
    for ziffer in range(10):
        sauber = zm801.image(f"digit{ziffer}")
        d = unterschiede(klecks, sauber)
        if d < wenigste:
            beste = ziffer
            wenigste = d
    print(f"Klecks {i + 1} sieht aus wie",
          f"{beste} ({wenigste} Pixel anders)")
    regal = regal + str(beste)
print("Regal", regal)

# der letzte Klecks neben seiner besten Vorlage
zm801.screen()
zeichnen(kleckse[-1], 24, 26, 15)
vorlage = zm801.image(f"digit{beste}")
zeichnen(vorlage, 88, 26, 2)
