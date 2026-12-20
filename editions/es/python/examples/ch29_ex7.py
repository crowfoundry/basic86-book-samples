def agregar(cosa, bolsa=None):
    if bolsa is None:
        bolsa = []
    bolsa.append(cosa)
    return bolsa

print(agregar("manzana"))
print(agregar("pera"))
