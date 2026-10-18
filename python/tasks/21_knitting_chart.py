# TASK: Knitting chart
# POINTS: 15
# BOOK: 17
# GOAL: Print Pia's 9 by 9 diamond chart in a frame. A square is # when its
# distance from the centre (rows plus columns) is exactly 4, or it is
# the centre itself; otherwise it is a dot.
# EXPECT:
# +---------+
# |....#....|
# |...#.#...|
# |..#...#..|
# |.#.....#.|
# |#...#...#|
# |.#.....#.|
# |..#...#..|
# |...#.#...|
# |....#....|
# +---------+
# END
# Pia's diamond chart
print("+" + "-" * 9 + "+")
for row in range(9):
    line = "|"
    for col in range(9):
        # TODO: # or . for this square.
        line = line + "."
    print(line + "|")
print("+" + "-" * 9 + "+")
