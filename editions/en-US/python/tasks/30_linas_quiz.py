# TASK: Lina's quiz
# POINTS: 15
# BOOK: 23
# GOAL: Ask Lina the four sums in the list, read her answers, say right or
# wrong (with the right answer), and print the score.
# INPUT:
# 7
# 10
# 4
# 12
# END
# EXPECT:
# 3 + 4 = Right!
# 2 x 5 = Right!
# 10 - 7 = Wrong, it is 3.
# 6 + 6 = Right!
# Score: 3 of 4
# END
# Lina's quiz
questions = ["3 + 4", "2 x 5", "10 - 7", "6 + 6"]
answers = [7, 10, 3, 12]

score = 0
guess = int(input(questions[0] + " = "))
if guess == answers[0]:
    print("Right!")
# TODO: ask all four questions with a loop,
# say what is wrong, and print the score.
