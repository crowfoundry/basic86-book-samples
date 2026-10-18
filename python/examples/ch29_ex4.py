grid = [[0] * 4 for _ in range(3)]
backup = [row[:] for row in grid]
grid[0][0] = 1
print("Grid row 0:  ", grid[0])
print("Backup row 0:", backup[0])
