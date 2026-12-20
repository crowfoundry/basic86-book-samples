punto = (80, 50)
x, y = punto
print("x vale", x, "e y vale", y)
print(divmod(17, 5))

def mas_frio_y_mas_calido(temperaturas):
    return min(temperaturas), max(temperaturas)

minima, maxima = mas_frio_y_mas_calido(
    [5, 3, 8, 11])
print(minima, maxima)
