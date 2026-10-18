# The sprite editor, with eight real rows.
# [[0] * 8] * 8 would be one row, eight tags.
grid = [[0] * 8 for row in range(8)]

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

# copy every row, not just the outer list
copy = [row[:] for row in grid]
copy[0][1] = 1  # paint the copy only
print("Copy has its own rows:",
      grid[0][1] == 0)
