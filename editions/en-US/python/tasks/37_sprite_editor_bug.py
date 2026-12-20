# TASK: The sprite editor bug
# POINTS: 15
# BOOK: 29
# GOAL: Edgar's editor makes an empty 8 by 8 grid with [[0] * 8] * 8 and
# paints the diagonal, but the whole picture fills up. Make the grid
# with separate rows, paint the diagonal, print it with # and ., count
# the painted pixels, and show the copy test.
# EXPECT:
# #.......
# .#......
# ..#.....
# ...#....
# ....#...
# .....#..
# ......#.
# .......#
# Painted: 8
# Copy has its own rows: True
# END
# Edgar's sprite editor
grid = [[0] * 8] * 8

for i in range(8):
    grid[i][i] = 1  # paint the diagonal

painted = 0
for row in grid:
    line = ""
    for pixel in row:
        if pixel == 1:
            line += "#"
            painted += 1
        else:
            line += "."
    print(line)
print("Painted:", painted)
# TODO: copy the grid row by row, paint the copy
# at row 0, column 1, and print the copy test.
