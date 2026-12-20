# TASK: The digit reader
# POINTS: 20
# BOOK: 27
# GOAL: The library scanner has three smudged shelf digits (in the starter as
# 8 by 8 lists of strings). Compare each with the ZM-801's clean
# templates zm801.image("digit0") to "digit9": count the pixels that
# differ, and the template with the fewest differences is the answer.
# Print the answer and the count for each, then the shelf number. Draw
# the last smudge (white) and its best template (green) side by side, 6
# pixels per square, at (24, 26) and (88, 26).
# EXPECT:
# Smudge 1 looks like 3 (2 pixels differ)
# Smudge 2 looks like 7 (4 pixels differ)
# Smudge 3 looks like 8 (5 pixels differ)
# Shelf 378
# END
# The digit reader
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
    # TODO: compare the pictures pixel by pixel.
    return 0


for row in zm801.image("digit3"):
    print(row)
# TODO: for every smudge, find the template with
# the fewest differences; print it, then the shelf
# number; draw the last smudge and its template.
