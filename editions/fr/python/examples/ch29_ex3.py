grille = [[0] * 4 for _ in range(3)]
sauvegarde = grille.copy()
grille[0][0] = 1
print("Sauvegarde :", sauvegarde[0])
print(sauvegarde is grille,
      sauvegarde[0] is grille[0])
