releves = [5, 3, 8, 6, 11, 9, 7]
print("De", min(releves), "à", max(releves))
moyenne = sum(releves) / len(releves)
print(f"Moyenne : {moyenne:.1f} degrés")
print("Dans l'ordre :", sorted(releves))
print("Trois premiers jours :", releves[0:3])
