# RETO: Etiquetas de precio
# PUNTOS: 10
# LIBRO: 11
# OBJETIVO: Imprime la lista de precios de la feria con los nombres a la izquierda
# y los precios a la derecha, con dos decimales. Guarda los precios en
# céntimos y divide entre 100 solo al imprimir.
# ESPERADO:
# Limonada          0.85
# Galleta           0.30
# Bufanda tejida   12.00
# ----------------------
# Total            13.15
# FIN
# La lista de precios de la feria, en céntimos
limonada = 85
galleta = 30
bufanda = 1200
total = limonada + galleta + bufanda

print(f"{'Limonada':<16}{limonada / 100}")
# POR HACER: pon cada precio a la derecha con
# dos decimales y añade las otras líneas y el
# total.
