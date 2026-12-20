grid = [[0] * 4 for _ in range(3)]
backup = grid.copy()
grid[0][0] = 1
print("Backup row 0:", backup[0])
print(backup is grid, backup[0] is grid[0])
