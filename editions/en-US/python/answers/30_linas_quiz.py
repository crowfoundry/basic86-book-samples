# Lina's quiz: two lists that match
# by position.
questions = ["3 + 4", "2 x 5",
             "10 - 7", "6 + 6"]
answers = [7, 10, 3, 12]

score = 0
for i in range(len(questions)):
    guess = int(input(questions[i] + " = "))
    if guess == answers[i]:
        print("Right!")
        score = score + 1
    else:
        print(f"Wrong, it is {answers[i]}.")
print(f"Score: {score} of {len(questions)}")
