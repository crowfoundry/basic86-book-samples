nomi = ["Pia", "Edgar", "Kris", "Benny"]
date = ["03-14", "11-02", "11-02", "03-14"]
for numero, nome in enumerate(nomi, 1):
    print(numero, nome, end="  ")
print()
for nome, data in zip(nomi, date):
    print(f"{nome}:{data}", end=" ")
