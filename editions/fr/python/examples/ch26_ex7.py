notes = [7, 9, 6, 10, 8]
doubles = [n * 2 for n in notes]
paires = [n for n in notes if n % 2 == 0]
print(doubles, paires)
noms = ["Pia", "Edgar", "Kris"]
print({nom: len(nom) for nom in noms})
print(sum(len(n) for n in noms), "perles")
print(any(n == 10 for n in notes),
      all(n >= 6 for n in notes))
