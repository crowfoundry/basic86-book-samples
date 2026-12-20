# L'âge du chien : input donne toujours du
# texte, alors l'âge devient un nombre
# avec int().
nom = input("Nom du chien ? ")
age = int(input("Âge ? "))

print(nom, "a", age, "ans d'humain et",
      age * 7, "ans de chien.")
print("L'an prochain :", (age + 1) * 7)
