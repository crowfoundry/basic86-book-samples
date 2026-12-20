# RETO: La lista compartida
# PUNTOS: 10
# LIBRO: 28
# OBJETIVO: Edgar copió la lista de la compra de Pía y le añadió papel
# cuadriculado, y ahora la lista de Pía también lo tiene. Arréglalo con
# un solo cambio para que cada uno tenga su propia lista, y escribe si
# los dos nombres señalan la misma lista.
# ESPERADO:
# Pía: lana, agujas
# Edgar: lana, agujas, papel cuadriculado
# ¿La misma lista? False
# FIN
# La lista compartida
lista_pia = ["lana", "agujas"]
lista_edgar = lista_pia
lista_edgar.append("papel cuadriculado")

print("Pía:", ", ".join(lista_pia))
print("Edgar:", ", ".join(lista_edgar))
# POR HACER: escribe si los dos nombres están en
# la misma lista.
