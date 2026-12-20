mardi = {"03", "07", "11", "01"}
jeudi = {"03", "11", "07", "05", "11"}
print(len(jeudi), "mois le jeudi")
print("Les deux :", sorted(mardi & jeudi))
print("Au moins un :", sorted(mardi | jeudi))
print("Mardi seul :", sorted(mardi - jeudi))
