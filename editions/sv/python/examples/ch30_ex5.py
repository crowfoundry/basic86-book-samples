deltagare = [("Pia", 52), ("Edgar", 47),
             ("Lina", 44)]
print(sorted(deltagare, key=lambda d: d[1]))
deltagare.sort(key=lambda d: d[0],
               reverse=True)
print(deltagare)
