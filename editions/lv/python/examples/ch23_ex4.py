temperaturas = [5, 3, 8, 6, 11, 9, 7]
print("Min:", min(temperaturas),
      "maks:", max(temperaturas))
videjais = (sum(temperaturas)
            / len(temperaturas))
print(f"Vidēji: {videjais:.1f} grādi")
print("Pēc kārtas:", sorted(temperaturas))
print("Pirmās trīs dienas:", temperaturas[0:3])
