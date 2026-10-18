# TASK: First picture
# POINTS: 10
# BOOK: 18
# GOAL: Draw a house: green ground, a white house, an orange roof, an orange
# sun and the word HOME. Print Picture done. at the end.
# EXPECT:
# Picture done.
# END
# A house with a sun
import zm801

zm801.screen()
zm801.rect(0, 80, 160, 20, 2, fill=True)
zm801.rect(55, 50, 40, 30, 15, fill=True)
# TODO: the roof, from (55, 50) up to (75, 30)
# and down to (95, 50); the sun at (130, 20)
# with radius 10; HOME at (59, 62) in black.
