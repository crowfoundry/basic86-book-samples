fahrer = [("Pia", 52), ("Edgar", 47),
          ("Lina", 44)]
print(sorted(fahrer, key=lambda r: r[1]))
fahrer.sort(key=lambda r: r[0], reverse=True)
print(fahrer)
