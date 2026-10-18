# An 8 x 8 chessboard of 10-pixel squares.
import zm801

zm801.screen()
white = 0
for row in range(8):
    for col in range(8):
        if (row + col) % 2 == 0:
            x = 40 + col * 10
            y = 10 + row * 10
            zm801.rect(x, y, 10, 10, 15,
                       fill=True)
            white = white + 1
        # black squares are already there
zm801.rect(39, 9, 82, 82, 6)  # the frame
print("White squares:", white)
