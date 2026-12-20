# AUFGABE: Der Ziffernleser
# PUNKTE: 20
# BUCH: 27
# ZIEL: Der Scanner der Bibliothek hat drei verschmierte Regalziffern (im
# Startprogramm als Listen von 8 Texten zu 8 Zeichen). Vergleich jede
# mit den sauberen Vorlagen des ZM-801, zm801.image("digit0") bis
# "digit9": Zähl die Pixel, die anders sind; die Vorlage mit den
# wenigsten Unterschieden ist die Antwort. Gib für jede die Antwort und
# die Zahl aus, dann die Regalnummer. Zeichne den letzten Klecks (weiß)
# und seine beste Vorlage (grün) nebeneinander, 6 Pixel pro Feld, bei
# (24, 26) und (88, 26).
# ERWARTET:
# Klecks 1 sieht aus wie 3 (2 Pixel anders)
# Klecks 2 sieht aus wie 7 (4 Pixel anders)
# Klecks 3 sieht aus wie 8 (5 Pixel anders)
# Regal 378
# ENDE
# Der Ziffernleser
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
    # TODO: Vergleich die Bilder Pixel für Pixel.
    return 0


for reihe in zm801.image("digit3"):
    print(reihe)
# TODO: Finde für jeden Klecks die Vorlage mit den
# wenigsten Unterschieden; gib sie aus, dann die
# Regalnummer; zeichne den letzten Klecks und
# seine Vorlage.
