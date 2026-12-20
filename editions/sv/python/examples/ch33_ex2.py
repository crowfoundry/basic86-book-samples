def hundar(text):
    try:
        alder = int(text)
    except ValueError as e:
        print("Inget tal:", e)
    else:
        print(alder, "är", alder * 7, "hundår")
    finally:
        print("(frågade om", repr(text) + ")")

hundar("4")
hundar("fyra")
