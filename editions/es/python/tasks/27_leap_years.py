# RETO: Años bisiestos
# PUNTOS: 15
# LIBRO: 21
# OBJETIVO: Escribe es_bisiesto(anio): divisible entre 4 pero no entre 100, o
# divisible entre 400. Escribe en una sola línea todos los años
# bisiestos de 1984 a 2028, y luego cuántos son.
# ESPERADO:
# 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028
# 12 años bisiestos
# FIN
# Años bisiestos
def es_bisiesto(anio):
    # POR HACER: la regla entera, no solo la mitad.
    return anio % 4 == 0


recuento = 0
for anio in range(1984, 2029):
    if es_bisiesto(anio):
        print(anio, end=" ")
        # POR HACER: cuenta también los bisiestos.
print()
print(recuento, "años bisiestos")
