betyg = [7, 9, 6, 10, 8]
dubblade = [b * 2 for b in betyg]
jamna = [b for b in betyg if b % 2 == 0]
print(dubblade, jamna)
namnen = ["Pia", "Edgar", "Kris"]
print({namn: len(namn) for namn in namnen})
print(sum(len(n) for n in namnen), "pärlor")
print(any(b == 10 for b in betyg),
      all(b >= 6 for b in betyg))
