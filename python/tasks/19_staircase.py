# TASK: The broken staircase
# POINTS: 10
# BOOK: 16
# GOAL: Climb steps 1 to 20 on one line. Step 13 is broken: skip it. Option is
# asleep on step 17: stop there and say so.
# EXPECT:
# 1 2 3 4 5 6 7 8 9 10 11 12 14 15 16 
# Option is asleep on step 17.
# END
# The broken staircase
for step in range(1, 21):
    # TODO: skip step 13, stop at step 17.
    print(step, end=" ")
