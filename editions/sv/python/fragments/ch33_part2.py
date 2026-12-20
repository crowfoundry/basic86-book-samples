    svar = input()
    try:
        pris = int(svar)
    except ValueError:
        print("Hanterat:", svar, "är inget pris")
        continue
