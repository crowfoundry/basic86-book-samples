marks = [7, 9, 6, 10, 8]
doubled = [m * 2 for m in marks]
even = [m for m in marks if m % 2 == 0]
print(doubled, even)
names = ["Pia", "Edgar", "Kris"]
print({name: len(name) for name in names})
print(sum(len(n) for n in names), "beads")
print(any(m == 10 for m in marks),
      all(m >= 6 for m in marks))
