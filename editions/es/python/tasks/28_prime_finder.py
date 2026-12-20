# RETO: Buscador de primos
# PUNTOS: 15
# LIBRO: 21
# OBJETIVO: Escribe es_primo(n), que prueba divisores desde 2 mientras d * d <= n,
# y escribe en una línea los primos del 1 al 50, y luego cuántos son.
# ESPERADO:
# 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
# 15 primos
# FIN
# Los números primos del 1 al 50
def es_primo(n):
    # POR HACER: prueba los divisores desde 2
    # mientras d * d <= n.
    return n % 2 == 1


recuento = 0
for n in range(1, 51):
    if es_primo(n):
        print(n, end=" ")
        recuento = recuento + 1
print()
print(recuento, "primos")
