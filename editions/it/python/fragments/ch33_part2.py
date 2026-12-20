    riga = input()
    try:
        prezzo = int(riga)
    except ValueError:
        print("Gestita:", riga, "non è valido")
        continue
