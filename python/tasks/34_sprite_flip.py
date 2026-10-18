# TASK: Sprite flip
# POINTS: 15
# BOOK: 27
# GOAL: Print Edgar's 5 by 5 flag sprite, then its mirror image, then the
# sprite turned a quarter clockwise, with an empty line between them.
# Draw the turned sprite on the screen too: white 8 by 8 squares for #,
# top-left at (60, 30).
# EXPECT:
# ##...
# #.#..
# #..#.
# #...#
# #####
# 
# ...##
# ..#.#
# .#..#
# #...#
# #####
# 
# #####
# #...#
# #..#.
# #.#..
# ##...
# END
# Edgar's flag sprite
import zm801

sprite = ["##...",
          "#.#..",
          "#..#.",
          "#...#",
          "#####"]

for row in sprite:
    print(row)
print()
# TODO: the mirror image, an empty line, the
# turned sprite, and the turned sprite on screen.
