import zm801

def draw_pine(x, height):
    top = 85 - height
    half = height // 3
    zm801.line(x, top, x - half, 85, 2)
    zm801.line(x, top, x + half, 85, 2)
    zm801.line(x - half, 85, x + half, 85, 2)
    zm801.rect(x - 1, 85, 3, 5, 6, fill=True)

zm801.screen()
zm801.line(0, 90, 159, 90, 2)
for i in range(5):
    draw_pine(16 + i * 32, 25 + i % 2 * 15)
