# RETO: El consejero de abrigos
# PUNTOS: 10
# LIBRO: 14
# OBJETIVO: Lee la temperatura y si llueve (sí o no). Por debajo de 5: abrigo de
# invierno; por debajo de 13: chaqueta; si no, camiseta. Si llueve,
# añade "y paraguas". Imprime la temperatura, lluvia o seco, y el
# consejo.
# ENTRADA:
# 12
# sí
# FIN
# ESPERADO:
# 12 grados, lluvia: chaqueta y paraguas.
# FIN
# El consejero de abrigos
temperatura = int(input())
llueve = input() == "sí"

if temperatura < 5:
    consejo = "abrigo de invierno"
else:
    consejo = "camiseta"
# POR HACER: chaqueta por debajo de 13, y
# paraguas cuando llueve.

tiempo = "lluvia" if llueve else "seco"
print(f"{temperatura} grados, {tiempo}:",
      consejo + ".")
