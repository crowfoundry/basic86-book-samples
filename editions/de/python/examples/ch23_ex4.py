temperaturen = [5, 3, 8, 6, 11, 9, 7]
print("Min:", min(temperaturen),
      "Max:", max(temperaturen))
durchschnitt = (sum(temperaturen)
                / len(temperaturen))
print(f"Schnitt: {durchschnitt:.1f} Grad")
print("Sortiert:", sorted(temperaturen))
print("Erste drei Tage:", temperaturen[0:3])
