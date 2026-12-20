noten = [7, 9, 6, 10, 8]
verdoppelt = [m * 2 for m in noten]
gerade = [m for m in noten if m % 2 == 0]
print(verdoppelt, gerade)
namen = ["Pia", "Edgar", "Kris"]
print({name: len(name) for name in namen})
print(sum(len(n) for n in namen), "Perlen")
print(any(m == 10 for m in noten),
      all(m >= 6 for m in noten))
