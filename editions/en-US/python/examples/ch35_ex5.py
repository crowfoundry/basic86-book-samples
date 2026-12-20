page = ["##.....#....",
        "##....###...",
        ".......#..#.",
        "..........##",
        ".##.....###.",
        "..#........."]
grid = [list(row) for row in page]

def fill(x, y, mark):
    if y < 0 or y >= len(grid):
        return 0
    if x < 0 or x >= len(grid[y]):
        return 0
    if grid[y][x] != "#":
        return 0
    grid[y][x] = mark
    return (1 + fill(x + 1, y, mark)
              + fill(x - 1, y, mark)
              + fill(x, y + 1, mark)
              + fill(x, y - 1, mark))

letters = "ABCDEFGHIJ"
sizes = []
for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == "#":
            mark = letters[len(sizes)]
            sizes.append(fill(x, y, mark))
for row in grid:
    print("".join(row))
print("Blots:", len(sizes), "sizes:", sizes)
