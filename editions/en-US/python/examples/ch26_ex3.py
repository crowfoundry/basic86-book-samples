names = ["Pia", "Edgar", "Kris", "Benny"]
dates = ["03-14", "11-02", "11-02", "03-14"]
for number, name in enumerate(names, 1):
    print(number, name, end="  ")
print()
for name, date in zip(names, dates):
    print(f"{name}:{date}", end=" ")
