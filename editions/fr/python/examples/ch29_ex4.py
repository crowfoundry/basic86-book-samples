grille = [[0] * 4 for _ in range(3)]
sauvegarde = [r[:] for r in grille]
grille[0][0] = 1
print("Grille     :", grille[0])
print("Sauvegarde :", sauvegarde[0])
