punto = (80, 50)
x, y = punto
print("x vale", x, "e y vale", y)
print(divmod(17, 5))

def piu_freddo_e_piu_caldo(temperature):
    return min(temperature), max(temperature)

minima, massima = piu_freddo_e_piu_caldo(
    [5, 3, 8, 11])
print(minima, massima)
