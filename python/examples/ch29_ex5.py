def paint(grid, x, y):
    grid[y][x] = 1

canvas = [[0] * 3 for _ in range(2)]
paint(canvas, 1, 0)
print(canvas)
times = [41, 38, 45]
print(sorted(times), times)
print(times.sort())
print(times)
