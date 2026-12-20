maze = ["#######",
        "#S....#",
        "#.###.#",
        "#.B#..#",
        "#######"]
directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def solve(x, y):
    if maze[y][x] == "#":
        return None
    if maze[y][x] == "B":
        return [(x, y)]
    for dx, dy in directions:
        path = solve(x + dx, y + dy)
        if path is not None:
            return [(x, y)] + path
    return None

print(solve(1, 1))
