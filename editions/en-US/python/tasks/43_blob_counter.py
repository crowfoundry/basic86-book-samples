# TASK: Blob counter
# POINTS: 20
# BOOK: 35
# GOAL: Mrs Hasha's scanned page has ink blots. Count the blots (groups of #
# touching up, down, left or right) with a recursive fill, and print how
# many, their sizes from biggest to smallest, and the biggest.
# EXPECT:
# Blots: 6
# Sizes: 5 5 4 4 2 1
# Biggest: 5
# END
# Counting the ink blots
page = ["##......#...",
        "##.....###..",
        "........#...",
        "..#.........",
        ".###....##..",
        "..#.....##..",
        "............",
        "#.........##"]

grid = [list(row) for row in page]
height = len(grid)
width = len(grid[0])


def fill(x, y):
    """Marks a whole blot, returns its size."""
    # TODO: return 0 outside the page or on any cell
    # other than "#"; otherwise mark it and add
    # the four neighbours.
    return 1


sizes = []
for y in range(height):
    for x in range(width):
        if grid[y][x] == "#":
            sizes.append(fill(x, y))
print("Blots:", len(sizes))
