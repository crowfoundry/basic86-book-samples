temperature = [5, 3, 8, 6, 11, 9, 7]
print("Min:", min(temperature),
      "max:", max(temperature))
media = sum(temperature) / len(temperature)
print(f"Media: {media:.1f} gradi")
print("In ordine:", sorted(temperature))
print("I primi tre giorni:", temperature[0:3])
