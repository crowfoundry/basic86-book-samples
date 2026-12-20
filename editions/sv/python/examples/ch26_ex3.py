namnen = ["Pia", "Edgar", "Kris", "Benny"]
datumen = ["03-14", "11-02", "11-02", "03-14"]
for nummer, namn in enumerate(namnen, 1):
    print(nummer, namn, end="  ")
print()
for namn, datum in zip(namnen, datumen):
    print(f"{namn}:{datum}", end=" ")
