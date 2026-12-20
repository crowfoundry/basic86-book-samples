# Le quiz de Lina : deux listes qui se
# correspondent par position.
questions = ["3 + 4", "2 x 5",
             "10 - 7", "6 + 6"]
reponses = [7, 10, 3, 12]

score = 0
for i in range(len(questions)):
    essai = int(input(questions[i] + " = "))
    if essai == reponses[i]:
        print("Juste !")
        score = score + 1
    else:
        print(f"Faux, c'est {reponses[i]}.")
print(f"Score : {score} sur {len(questions)}")
