def anios_perro(texto):
    try:
        edad = int(texto)
    except ValueError as e:
        print("No es un número:", e)
    else:
        print(edad, "son", edad * 7,
              "años de perro")
    finally:
        print("(preguntaste por",
              repr(texto) + ")")

anios_perro("4")
anios_perro("cuatro")
