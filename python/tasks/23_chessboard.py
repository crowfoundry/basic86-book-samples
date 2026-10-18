# TASK: Chessboard
# POINTS: 10
# BOOK: 19
# GOAL: Draw an 8 by 8 chessboard of 10-pixel squares starting at (40, 10),
# white where (row + col) % 2 == 0 and black otherwise, with an orange
# frame round it. Print how many white squares you drew.
# EXPECT:
# White squares: 32
# END
# A chessboard
import zm801

zm801.screen()
white = 0
for row in range(8):
    # TODO: a loop for the columns, and a white
    # square where (row + col) % 2 == 0.
    zm801.rect(40, 10 + row * 10, 10, 10, 15, fill=True)
zm801.rect(39, 9, 82, 82, 6)
print("White squares:", white)
