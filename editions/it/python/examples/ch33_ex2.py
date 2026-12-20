def anni_da_cane(testo):
    try:
        eta = int(testo)
    except ValueError as e:
        print("Non è un numero:", e)
    else:
        print(eta, "anni sono", eta * 7,
              "anni da cane")
    finally:
        print("(domanda su", repr(testo) + ")")

anni_da_cane("4")
anni_da_cane("quattro")
