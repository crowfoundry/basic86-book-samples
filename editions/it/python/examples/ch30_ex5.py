concorrenti = [("Pia", 52), ("Edgar", 47),
               ("Lina", 44)]
print(sorted(concorrenti, key=lambda r: r[1]))
concorrenti.sort(key=lambda r: r[0],
                 reverse=True)
print(concorrenti)
