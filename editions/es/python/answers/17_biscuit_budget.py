# Las galletas de Option: un día entero
# necesita 3.
galletas = 20
por_dia = 3
dia = 0

while galletas >= por_dia:
    galletas = galletas - por_dia
    dia = dia + 1
    print(f"Día {dia}: quedan {galletas}")

print("Quedan", galletas,
      "para el fin de semana")
