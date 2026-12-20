# TASK: Forest
# POINTS: 10
# BOOK: 20
# GOAL: Write draw_tree(x, height): an orange trunk 4 wide from the ground (y
# = 90) up height pixels, and a filled green circle of radius 8 on top.
# Plant five trees at x = 20, 50, 80, 110 and 140 with heights 20, 30,
# 25, 35 and 15, then print how many.
# EXPECT:
# 5 trees planted
# END
# Edgar's forest
import zm801

zm801.screen()
# one tree, written out by hand
zm801.rect(18, 70, 4, 20, 6, fill=True)
zm801.circle(20, 70, 8, 2, fill=True)
# TODO: turn the tree into draw_tree(x, height)
# and plant all five trees with it.
print("1 tree planted")
