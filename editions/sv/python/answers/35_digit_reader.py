# Sifferläsaren: jämför varje kladd med de
# tio rena mallarna. Mallen med minst
# olika pixlar vinner.
import zm801

flackar = [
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


def skillnader(a, b):
    """Hur många pixlar som skiljer sig."""
    antal = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                antal += 1
    return antal


def rita(bild, vanster, topp, farg):
    """Ritar en bild, 6 pixlar per ruta."""
    for y in range(8):
        for x in range(8):
            if bild[y][x] == "#":
                zm801.rect(vanster + x * 6,
                           topp + y * 6,
                           6, 6, farg,
                           fill=True)


hylla = ""
for i, flack in enumerate(flackar):
    basta = 0
    farst = 64  # flest möjliga skillnader
    for siffra in range(10):
        ren = zm801.image(f"digit{siffra}")
        d = skillnader(flack, ren)
        if d < farst:
            basta = siffra
            farst = d
    print(f"Kladd {i + 1} liknar {basta}",
          f"({farst} pixlar skiljer sig)")
    hylla = hylla + str(basta)
print("Hylla", hylla)

# den sista kladden bredvid sin bästa mall
zm801.screen()
rita(flackar[-1], 24, 26, 15)
rita(zm801.image(f"digit{basta}"), 88, 26, 2)
