def partager(biscuits, chiens):
    if biscuits < 0:
        pourquoi = "pas de biscuits négatifs"
        raise ValueError(pourquoi)
    return biscuits // chiens

for b, c in [(12, 3), (-5, 2), (9, 0)]:
    try:
        chacun = partager(b, c)
        print(f"{b} pour {c} : {chacun}")
    except ValueError as e:
        print("Refusé :", e)
    except ZeroDivisionError as e:
        print("Pas de chien aujourd'hui :", e)
