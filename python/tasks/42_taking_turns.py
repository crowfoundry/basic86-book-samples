# TASK: Taking turns
# POINTS: 15
# BOOK: 34
# GOAL: Pia has three rows to knit, Edgar has two pixels to draw and Lina
# wants four turns to say “Again!”. Give each generator one turn at a
# time and print what it does. When it reaches StopIteration, take it
# out of the queue. How many turns did they take altogether?
# EXPECT:
# Pia knits row 1
# Edgar draws pixel 1
# Lina says again 1
# Pia knits row 2
# Edgar draws pixel 2
# Lina says again 2
# Pia knits row 3
# Lina says again 3
# Lina says again 4
# All done after 9 turns
# END
# Three jobs take turns
def knit(rows):
    for row in range(1, rows + 1):
        yield f"Pia knits row {row}"


# TODO: draw(pixels) and again(times), like knit.

queue = [knit(3)]
turns = 0
# TODO: take the first job, give it one turn with
# next(), and put it back at the end of the queue,
# unless it is finished (StopIteration).
print(f"All done after {turns} turns")
