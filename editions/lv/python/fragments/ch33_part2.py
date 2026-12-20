    rindina = input()
    try:
        cena = int(rindina)
    except ValueError:
        print("Apstrādāts:", rindina, "nav cena")
        continue
