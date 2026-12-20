# La lista de precios de la feria. Los precios
# siguen en céntimos; solo dividimos entre 100
# para imprimir.
limonada = 85
galleta = 30
bufanda = 1200
total = limonada + galleta + bufanda

# :<16 rellena a la derecha del nombre,
# :>6.2f pone el precio a la derecha
print(f"{'Limonada':<16}{limonada/100:>6.2f}")
print(f"{'Galleta':<16}{galleta/100:>6.2f}")
nombre = "Bufanda tejida"
print(f"{nombre:<16}{bufanda/100:>6.2f}")
print("-" * 22)
print(f"{'Total':<16}{total/100:>6.2f}")
