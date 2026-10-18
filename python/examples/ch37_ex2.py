import zm801

maze = ["###############",
        "#S....#.......#",
        "#.###.#.#######",
        "#.#...#.#...#.#",
        "#.#.###.#.#.#.#",
        "#.#.....#.#...#",
        "#.#######.###.#",
        "#.........#..B#",
        "###############"]
directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
visited = set()

def square(x, y, colour):
    zm801.rect(5 + x * 10, 5 + y * 10, 10, 10,
               colour, fill=True)

def solve(x, y):
    if maze[y][x] == "#" or (x, y) in visited:
        return None
    visited.add((x, y))
    square(x, y, 6)
    zm801.show()
    if maze[y][x] == "B":
        return [(x, y)]
    for dx, dy in directions:
        path = solve(x + dx, y + dy)
        if path is not None:
            return [(x, y)] + path
    square(x, y, 8)
    zm801.show()
    return None

zm801.screen()
for y in range(len(maze)):
    for x in range(len(maze[y])):
        if maze[y][x] == "#":
            square(x, y, 15)
path = solve(1, 1)
square(13, 7, 2)
print("Steps to Option:", len(path) - 1)
print("Squares tried:", len(visited))
