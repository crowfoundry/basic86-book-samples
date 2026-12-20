temperaturer = [5, 3, 8, 6, 11, 9, 7]
t = temperaturer
print("Min:", min(t), "max:", max(t))
medel = sum(t) / len(t)
print(f"Medel: {medel:.1f} grader")
print("I ordning:", sorted(t))
print("Tre första dagarna:", t[0:3])
