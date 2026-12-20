def crea_moltiplicatore(n):
    def moltiplica(x):
        return x * n
    return moltiplica

doppio = crea_moltiplicatore(2)
triplo = crea_moltiplicatore(3)
print(doppio(21), triplo(5))
