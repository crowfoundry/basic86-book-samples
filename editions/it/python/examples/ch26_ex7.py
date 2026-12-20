voti = [7, 9, 6, 10, 8]
doppi = [v * 2 for v in voti]
pari = [v for v in voti if v % 2 == 0]
print(doppi, pari)
nomi = ["Pia", "Edgar", "Kris"]
print({nome: len(nome) for nome in nomi})
print(sum(len(n) for n in nomi), "perline")
print(any(v == 10 for v in voti),
      all(v >= 6 for v in voti))
