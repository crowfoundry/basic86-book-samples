nombres = ["Pía", "Edgar", "Kris", "Benny"]
fechas = ["03-14", "11-02", "11-02", "03-14"]
vistas = set()
for nombre, fecha in zip(nombres, fechas):
    if fecha in vistas:
        print("Gemelo de cumpleaños:",
              nombre, fecha)
    vistas.add(fecha)
print(len(vistas), "cumpleaños distintos")
