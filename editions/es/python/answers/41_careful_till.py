# La caja cuidadosa: avisa de las líneas
# malas y suma los precios buenos.
precios = []
for numero in range(1, 7):
    linea = input()
    try:
        precio = int(linea)
        if precio < 0:
            raise ValueError(
                "un precio no puede ser"
                + " negativo")
    except ValueError as e:
        print(f"Línea {numero}: {repr(linea)}",
              f"no es un precio ({e})")
    else:
        precios.append(precio)

print(f"{len(precios)} precios,",
      f"total {sum(precios)} c")
print(f"El más caro: {max(precios)} c")
