# Gemelos de cumpleaños: ¿qué fechas se
# repiten?
miembros = [
    ("Pía", "03-14"), ("Edgar", "11-02"),
    ("Lina", "11-02"), ("Benny", "03-14"),
    ("Option", "07-30"), ("Kris", "11-02"),
    ("Oskar", "05-09"), ("Laura", "01-21"),
    ("Gus", "09-17"),
]

# un diccionario de cada fecha a una lista
# de nombres
por_fecha = {}
for nombre, fecha in miembros:
    if fecha not in por_fecha:
        por_fecha[fecha] = []
    por_fecha[fecha].append(nombre)

for fecha in sorted(por_fecha):
    nombres = por_fecha[fecha]
    if len(nombres) > 1:
        print(f"{fecha}:", ", ".join(nombres))

# un conjunto guarda cada mes una sola vez
meses = {fecha[:2]
         for nombre, fecha in miembros}
print("Meses distintos:", len(meses))
