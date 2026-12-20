nombres = ["Pía", "Edgar", "Kris", "Benny"]
fechas = ["03-14", "11-02", "11-02", "03-14"]
for numero, nombre in enumerate(nombres, 1):
    print(numero, nombre, end="  ")
print()
for nombre, fecha in zip(nombres, fechas):
    print(f"{nombre}:{fecha}", end=" ")
