namen = ["Pia", "Edgar", "Kris", "Benny"]
daten = ["03-14", "11-02", "11-02", "03-14"]
for zahl, name in enumerate(namen, 1):
    print(zahl, name, end="  ")
print()
for name, datum in zip(namen, daten):
    print(f"{name}:{datum}", end=" ")
