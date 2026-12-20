def repartir(galletas, perros):
    if galletas < 0:
        motivo = "no hay galletas negativas"
        raise ValueError(motivo)
    return galletas // perros

for galletas, perros in [(12, 3), (-5, 2),
                         (9, 0)]:
    try:
        cada_uno = repartir(galletas, perros)
        print(f"{galletas} entre {perros}:",
              cada_uno)
    except ValueError as e:
        print("Rechazado:", e)
    except ZeroDivisionError as e:
        print("Hoy no hay perros:", e)
