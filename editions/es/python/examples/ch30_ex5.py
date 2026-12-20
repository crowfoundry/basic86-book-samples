corredores = [("Pía", 52), ("Edgar", 47),
              ("Lina", 44)]
print(sorted(corredores,
             key=lambda r: r[1]))
corredores.sort(key=lambda r: r[0],
                reverse=True)
print(corredores)
