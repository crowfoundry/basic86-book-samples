# Los años bisiestos de 1984 a 2028.
def es_bisiesto(anio):
    if anio % 400 == 0:
        return True
    return anio % 4 == 0 and anio % 100 != 0


recuento = 0
for anio in range(1984, 2029):
    if es_bisiesto(anio):
        print(anio, end=" ")
        recuento = recuento + 1
print()
print(recuento, "años bisiestos")
