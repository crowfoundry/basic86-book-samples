# RETO: Precios de las entradas
# PUNTOS: 10
# LIBRO: 14
# OBJETIVO: Lee una edad e imprime la entrada del museo: menos de 7, gratis; de 7
# a 15, infantil, 150 c; de 16 a 64, adulto, 300 c; 65 o más, jubilado,
# 150 c. EVALUAR usa el caso límite 16.
# ENTRADA:
# 16
# FIN
# ESPERADO:
# Edad 16: adulto, 300 c
# FIN
# Entradas del museo
edad = int(input())

if edad < 7:
    tipo = "gratis"
    precio = 0
else:
    tipo = "infantil"
    precio = 150
# POR HACER: añade las ramas de adulto y
# jubilado con elif.

print(f"Edad {edad}: {tipo}, {precio} c")
