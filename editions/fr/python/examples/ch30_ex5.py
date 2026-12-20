coureurs = [("Pia", 52), ("Edgar", 47),
            ("Lina", 44)]
print(sorted(coureurs, key=lambda c: c[1]))
coureurs.sort(key=lambda c: c[0], reverse=True)
print(coureurs)
