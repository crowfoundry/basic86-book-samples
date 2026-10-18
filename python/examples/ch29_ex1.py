grid = [[0] * 8] * 8
grid[2][5] = 1
for row in grid:
    print("".join(str(p) for p in row))
