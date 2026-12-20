    zeile = input()
    try:
        preis = int(zeile)
    except ValueError:
        print("Abgefangen:", zeile,
              "ist kein Preis")
        continue
