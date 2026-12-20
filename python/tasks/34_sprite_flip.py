# TASK: Sprite flip
# POINTS: 15
# BOOK: 27
# GOAL: Print Edgar’s 5 × 5 letter R, its mirror image and the original R
# turned a quarter clockwise. Leave an empty line between pictures. Draw
# the rotated R on the screen with white 8 by 8 squares for #, starting
# at (60, 30).
# EXPECT:
# ####.
# #...#
# ####.
# #..#.
# #...#
#
# .####
# #...#
# .####
# .#..#
# #...#
#
# #####
# ..#.#
# ..#.#
# .##.#
# #..#.
# END
# Edgar's letter R
import zm801

sprite = ["####.",
          "#...#",
          "####.",
          "#..#.",
          "#...#"]

for row in sprite:
    print(row)
print()
# TODO: the mirror image, an empty line, the
# turned sprite, and the turned sprite on screen.
