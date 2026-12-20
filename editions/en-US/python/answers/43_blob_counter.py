# Counting the ink blots on a scanned page.
page = ["##......#...",
        "##.....###..",
        "........#...",
        "..#.........",
        ".###....##..",
        "..#.....##..",
        "............",
        "#.........##"]

# text cannot be changed, so make a grid
# of lists that fill can mark
grid = [list(row) for row in page]
height = len(grid)
width = len(grid[0])


def fill(x, y):
    """Marks a whole blot, returns its size."""
    if not 0 <= x < width:
        return 0  # outside the page
    if not 0 <= y < height:
        return 0
    if grid[y][x] != "#":
        return 0  # empty, or marked already
    grid[y][x] = "o"  # counted
    return (1 + fill(x + 1, y) + fill(x - 1, y)
            + fill(x, y + 1) + fill(x, y - 1))


sizes = []
for y in range(height):
    for x in range(width):
        if grid[y][x] == "#":
            sizes.append(fill(x, y))

sizes.sort(reverse=True)
print("Blots:", len(sizes))
print("Sizes:",
      " ".join(str(s) for s in sizes))
print("Biggest:", sizes[0])
