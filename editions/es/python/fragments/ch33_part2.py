    linea = input()
    try:
        precio = int(linea)
    except ValueError:
        print("Capturada:", linea,
              "no es un precio")
        continue
