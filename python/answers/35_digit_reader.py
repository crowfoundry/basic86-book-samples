# The digit reader: compare each smudge with
# the ten clean templates. The template with
# the fewest different pixels wins.
import zm801

smudges = [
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


def differences(a, b):
    """How many pixels of a and b differ."""
    count = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                count += 1
    return count


def draw(picture, left, top, colour):
    """Draws a picture, 6 pixels per square."""
    for y in range(8):
        for x in range(8):
            if picture[y][x] == "#":
                zm801.rect(left + x * 6,
                           top + y * 6,
                           6, 6, colour,
                           fill=True)


shelf = ""
for i, smudge in enumerate(smudges):
    best = 0
    fewest = 64  # maximum possible differences
    for digit in range(10):
        clean = zm801.image(f"digit{digit}")
        d = differences(smudge, clean)
        if d < fewest:
            best = digit
            fewest = d
    print(f"Smudge {i + 1} looks like {best}",
          f"({fewest} pixels differ)")
    shelf = shelf + str(best)
print("Shelf", shelf)

# the last smudge beside its best template
zm801.screen()
draw(smudges[-1], 24, 26, 15)
draw(zm801.image(f"digit{best}"), 88, 26, 2)
