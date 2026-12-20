def dividi(biscotti, cani):
    if biscotti < 0:
        perche = "niente biscotti negativi"
        raise ValueError(perche)
    return biscotti // cani

for biscotti, cani in [(12, 3), (-5, 2),
                       (9, 0)]:
    try:
        a_testa = dividi(biscotti, cani)
        print(f"{biscotti}/{cani}: {a_testa}")
    except ValueError as e:
        print("Rifiutato:", e)
    except ZeroDivisionError as e:
        print("Niente cani oggi:", e)
