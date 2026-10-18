# TASK: The maze runner
# POINTS: 20
# BOOK: 37
# GOAL: Find the way from the door S to Option B with a recursive solve(x, y)
# that tries right, down, left, up, marks the path with *, and unmarks
# dead ends. Print the solved maze and the steps, and draw it: walls
# white, path and door orange, Option green, 10-pixel cells from (35,
# 15).
# EXPECT:
# #########
# #S**#***#
# #.#*#*#*#
# #.#***#*#
# #.#####*#
# #...#..B#
# #########
# Steps: 14
# END
# The maze runner
import zm801

plan = ["#########",
        "#S..#...#",
        "#.#.#.#.#",
        "#.#...#.#",
        "#.#####.#",
        "#...#..B#",
        "#########"]
maze = [list(row) for row in plan]


def solve(x, y):
    """True if B can be reached from (x, y)."""
    # TODO: True on B, False on a wall or a marked
    # cell; mark, try right, down, left, up; if
    # nothing works, unmark and return False.
    return False


maze[1][1] = "."  # the door is floor while we search
solve(1, 1)
maze[1][1] = "S"
for row in maze:
    print("".join(row))
