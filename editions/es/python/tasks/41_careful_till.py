# RETO: La caja cuidadosa
# PUNTOS: 15
# LIBRO: 33
# OBJETIVO: Lee seis líneas de precios. Convierte cada una en un int dentro de
# try; los precios negativos lanzan tu propio ValueError("un precio no
# puede ser negativo"). Avisa de las líneas malas con el motivo, suma
# las buenas y escribe la más cara.
# ENTRADA:
# 85
# 8O
# 120
#
# -30
# 45
# FIN
# ESPERADO:
# Línea 2: '8O' no es un precio (invalid literal for int() with base 10: '8O')
# Línea 4: '' no es un precio (invalid literal for int() with base 10: '')
# Línea 5: '-30' no es un precio (un precio no puede ser negativo)
# 3 precios, total 250 c
# El más caro: 120 c
# FIN
# La caja cuidadosa
precios = []
for numero in range(1, 7):
    linea = input()
    # POR HACER: captura el ValueError, rechaza
    # los precios negativos y avisa de las
    # líneas malas.
    precios.append(int(linea))

print(f"{len(precios)} precios, total {sum(precios)} c")
print(f"El más caro: {max(precios)} c")
