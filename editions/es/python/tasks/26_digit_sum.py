# RETO: Suma de dígitos
# PUNTOS: 10
# LIBRO: 21
# OBJETIVO: Escribe suma_digitos(n), que devuelve la suma de las cifras de n
# usando % y // (sin pasar a texto). Escríbela para 1986, 2026 y 99999.
# ESPERADO:
# 1986: 24
# 2026: 10
# 99999: 45
# FIN
# La suma de las cifras de un número
def suma_digitos(n):
    total = 0
    # POR HACER: suma todas las cifras, no solo
    # la última.
    total = total + n % 10
    return total


print("1986:", suma_digitos(1986))
print("2026:", suma_digitos(2026))
print("99999:", suma_digitos(99999))
