noms = ["Pia", "Edgar", "Kris", "Benny"]
dates = ["03-14", "11-02", "11-02", "03-14"]
for numero, nom in enumerate(noms, 1):
    print(numero, nom, end="  ")
print()
for nom, date in zip(noms, dates):
    print(f"{nom}:{date}", end=" ")
