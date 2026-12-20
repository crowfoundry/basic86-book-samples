# DÉFI: Le quiz de Lina
# POINTS: 15
# LIVRE: 23
# BUT: Pose à Lina les quatre calculs de la liste, lis ses réponses, dis si
# c'est juste ou faux (avec la bonne réponse), et affiche le score.
# ENTRÉE:
# 7
# 10
# 4
# 12
# FIN
# ATTENDU:
# 3 + 4 = Juste !
# 2 x 5 = Juste !
# 10 - 7 = Faux, c'est 3.
# 6 + 6 = Juste !
# Score : 3 sur 4
# FIN
# Le quiz de Lina
questions = ["3 + 4", "2 x 5", "10 - 7", "6 + 6"]
reponses = [7, 10, 3, 12]

score = 0
essai = int(input(questions[0] + " = "))
if essai == reponses[0]:
    print("Juste !")
# À FAIRE : pose les quatre questions avec une boucle,
# dis ce qui est faux, et affiche le score.
