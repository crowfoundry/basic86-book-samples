# TASK: The Game of Life
# POINTS: 20
# BOOK: 40
# GOAL: On a 40 by 25 grid of cells (4 by 4 pixels each), start with the
# glider, blinker and block from the starter. Each generation: a live
# cell with 2 or 3 live neighbours lives, a dead cell with exactly 3 is
# born, and everything else dies or stays dead (cells outside the grid
# are dead). Show generations 0 to 40 as frames (green cells, white
# frame round the screen) and print the number of live cells every 10
# generations.
# EXPECT:
# Generation 0: 12 alive
# Generation 10: 12 alive
# Generation 20: 12 alive
# Generation 30: 14 alive
# Generation 40: 7 alive
# END
# The Game of Life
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
    """Live cells round (x, y)."""
    # TODO: count the eight cells around,
    # skipping the cells outside the grid.
    return 0


def step(grid):
    """The next generation, as a new grid."""
    # TODO: build a new grid by the three rules.
    return grid


zm801.screen()
for generation in range(41):
    if generation > 0:
        grid = step(grid)
    # TODO: draw the cells and the frame, show().
    if generation % 10 == 0:
        alive = sum(row.count(True) for row in grid)
        print(f"Generation {generation}: {alive} alive")
