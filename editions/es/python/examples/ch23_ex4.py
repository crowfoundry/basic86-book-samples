temperaturas = [5, 3, 8, 6, 11, 9, 7]
print("Mín.:", min(temperaturas),
      "máx.:", max(temperaturas))
total = sum(temperaturas)
promedio = total / len(temperaturas)
print(f"Promedio: {promedio:.1f} grados")
print("Ordenadas:", sorted(temperaturas))
print("Tres primeros días:", temperaturas[0:3])
