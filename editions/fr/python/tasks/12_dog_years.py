# DÉFI: L'âge du chien
# POINTS: 10
# LIVRE: 12
# BUT: Demande le nom et l’âge d’un chien. Pour cet exercice, une année du
# calendrier vaut sept années de chien. Affiche le résultat pour cette
# année et pour l’année prochaine. Le test fournit ses propres
# réponses : respecte aussi le texte des questions.
# ENTRÉE:
# Option
# 4
# FIN
# ATTENDU:
# Nom du chien ? Âge ? Option a 4 ans d'humain et 28 ans de chien.
# L'an prochain : 35
# FIN
# L'âge du chien
nom = input("Nom du chien ? ")
age = input("Âge ? ")
# À FAIRE : pourquoi 4 fois 7 ne fait pas 28 ici ? Corrige,
# puis affiche aussi l'âge de chien de l'année prochaine.
print(nom, "a", age, "ans d'humain et",
      age * 7, "ans de chien.")
