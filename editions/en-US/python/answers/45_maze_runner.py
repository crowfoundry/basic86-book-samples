# The maze runner: from the door S to
# Option B, by trying and stepping back.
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
    if maze[y][x] == "B":
        return True
    if maze[y][x] != ".":
        return False  # a wall, or been here
    maze[y][x] = "*"  # on the path, for now
    # try right and down, then left and up
    if solve(x + 1, y) or solve(x, y + 1):
        return True
    if solve(x - 1, y) or solve(x, y - 1):
        return True
    maze[y][x] = "."  # a dead end: step back
    return False


# the door is floor while we search
maze[1][1] = "."
solve(1, 1)
maze[1][1] = "S"

steps = 1  # the last step onto B
for row in maze:
    print("".join(row))
    steps += row.count("*")
print("Steps:", steps)

zm801.screen()
colours = {"#": 15, "*": 6, "S": 6, "B": 2}
for y in range(len(maze)):
    for x in range(len(maze[y])):
        cell = maze[y][x]
        if cell in colours:
            left = 35 + x * 10
            top = 15 + y * 10
            colour = colours[cell]
            zm801.rect(left, top, 10, 10,
                       colour, fill=True)
