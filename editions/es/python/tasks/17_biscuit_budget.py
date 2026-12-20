# RETO: Presupuesto de galletas
# PUNTOS: 10
# LIBRO: 15
# OBJETIVO: Option tiene 20 galletas y se come 3 al día. Imprime cuántas quedan
# después de cada día entero mientras haya bastantes, y luego la línea
# del fin de semana.
# ESPERADO:
# Día 1: quedan 17
# Día 2: quedan 14
# Día 3: quedan 11
# Día 4: quedan 8
# Día 5: quedan 5
# Día 6: quedan 2
# Quedan 2 para el fin de semana
# FIN
# Las galletas de Option
galletas = 20
por_dia = 3
dia = 0
# POR HACER: repite mientras haya bastantes
# galletas.
galletas = galletas - por_dia
dia = dia + 1
print(f"Día {dia}: quedan {galletas}")
