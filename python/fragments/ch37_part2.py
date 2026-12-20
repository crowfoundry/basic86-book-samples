visited = set()

def solve(x, y):
    if maze[y][x] == "#" or (x, y) in visited:
        return None
    visited.add((x, y))
