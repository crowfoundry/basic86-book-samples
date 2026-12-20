# The Game of Life on a 40 x 25 grid.
import zm801

WIDTH = 40
HEIGHT = 25

grid = [[False] * WIDTH for y in range(HEIGHT)]
# a glider (it crawls down and right),
# a blinker and a block
start = [(3, 2), (4, 3), (2, 4), (3, 4),
         (4, 4), (31, 5), (32, 5), (33, 5),
         (7, 13), (8, 13), (7, 14), (8, 14)]
for x, y in start:
    grid[y][x] = True


def neighbours(grid, x, y):
    """Live cells round (x, y); outside the
    grid every cell is dead."""
    count = 0
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            nx = x + dx
            ny = y + dy
            if dx == 0 and dy == 0:
                continue  # not the cell itself
            if not 0 <= nx < WIDTH:
                continue  # left or right
            if not 0 <= ny < HEIGHT:
                continue  # above or below
            if grid[ny][nx]:
                count += 1
    return count


def step(grid):
    """The next generation, as a new grid."""
    new = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            n = neighbours(grid, x, y)
            row.append(n == 3 or
                       (grid[y][x] and n == 2))
        new.append(row)
    return new


def draw(grid):
    zm801.cls()
    for y in range(HEIGHT):
        for x in range(WIDTH):
            if grid[y][x]:
                zm801.rect(x * 4, y * 4, 4, 4,
                           2, fill=True)
    zm801.rect(0, 0, 160, 100, 15)  # frame
    zm801.show()


zm801.screen()
for generation in range(41):
    if generation > 0:
        grid = step(grid)
    draw(grid)
    if generation % 10 == 0:
        alive = sum(row.count(True)
                    for row in grid)
        print(f"Generation {generation}:",
              f"{alive} alive")
