# TASK: The shared list
# POINTS: 10
# BOOK: 28
# GOAL: Edgar copied Pia's shopping list and added graph paper, and now Pia's
# list has it too. Fix it with one change so each has their own list,
# and print whether the two names point at the same list.
# EXPECT:
# Pia: yarn, needles
# Edgar: yarn, needles, graph paper
# Same list? False
# END
# The shared list
pia_list = ["yarn", "needles"]
edgar_list = pia_list
edgar_list.append("graph paper")

print("Pia:", ", ".join(pia_list))
print("Edgar:", ", ".join(edgar_list))
# TODO: print whether both names are on one list.
