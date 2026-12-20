def alive(grid, x, y):
    if y < 0 or y >= len(grid):
        return False
    if x < 0 or x >= len(grid[y]):
        return False
    return grid[y][x] == "#"

def neighbours(grid, x, y):
    count = 0
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if (dx, dy) != (0, 0):
                if alive(grid, x + dx, y + dy):
                    count += 1
    return count

def step(grid):
    new = []
    for y in range(len(grid)):
        row = ""
        for x in range(len(grid[y])):
            n = neighbours(grid, x, y)
            lives = alive(grid, x, y)
            if n == 3 or (n == 2 and lives):
                row += "#"
            else:
                row += "."
        new.append(row)
    return new

grid = [".....", ".....", ".###.",
        ".....", "....."]
saved = []
for generation in range(3):
    saved.append(grid)
    grid = step(grid)
for y in range(len(grid)):
    rows = [one[y] for one in saved]
    print("   ".join(rows))
