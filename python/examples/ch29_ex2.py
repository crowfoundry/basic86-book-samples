grid = [[0] * 8 for _ in range(8)]
grid[2][5] = 1
print(grid[0] is grid[7])
print([row[5] for row in grid])
