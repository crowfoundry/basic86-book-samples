def crear_multiplicador(n):
    def multiplicar(x):
        return x * n
    return multiplicar

doble = crear_multiplicador(2)
triple = crear_multiplicador(3)
print(doble(21), triple(5))
