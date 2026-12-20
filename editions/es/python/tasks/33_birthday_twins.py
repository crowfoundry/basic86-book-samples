# RETO: Gemelos de cumpleaños
# PUNTOS: 10
# LIBRO: 26
# OBJETIVO: A partir de la lista de parejas (nombre, cumpleaños), escribe las
# fechas que comparte más de un miembro, con sus nombres y ordenadas por
# fecha; luego, cuántos meses distintos aparecen (con un conjunto por
# comprensión).
# ESPERADO:
# 03-14: Pía, Benny
# 11-02: Edgar, Lina, Kris
# Meses distintos: 6
# FIN
# Gemelos de cumpleaños
miembros = [
    ("Pía", "03-14"), ("Edgar", "11-02"),
    ("Lina", "11-02"), ("Benny", "03-14"),
    ("Option", "07-30"), ("Kris", "11-02"),
    ("Oskar", "05-09"), ("Laura", "01-21"),
    ("Gus", "09-17"),
]

for nombre, fecha in miembros:
    print(fecha + ":", nombre)
# POR HACER: junta en un diccionario los nombres
# de cada fecha, escribe solo las fechas
# repetidas, en orden, y cuenta los meses
# distintos con un conjunto por comprensión.
