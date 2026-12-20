# Una aventura diminuta: un diccionario de
# salas, cada una con su descripción y un
# diccionario de salidas.
salas = {
    "pasillo": {
        "descripcion":
            "Estás en el pasillo.",
        "salidas": {"norte": "biblioteca",
                    "este": "aula 14"},
    },
    "biblioteca": {
        "descripcion":
            "Estás en la biblioteca.",
        "salidas": {"sur": "pasillo",
                    "este": "almacén"},
    },
    "almacén": {
        "descripcion":
            "Estás en el almacén.",
        "salidas": {"oeste": "biblioteca"},
    },
    "aula 14": {
        "descripcion":
            "Estás en el aula 14.",
        "salidas": {"oeste": "pasillo"},
    },
}


def describir(aqui):
    sala = salas[aqui]
    puertas = ", ".join(sala["salidas"])
    print(sala["descripcion"], "Puertas:",
          puertas + ".")


aqui = "pasillo"
galleta_en = "almacén"  # dónde está
tiene_galleta = False
describir(aqui)
while True:
    orden = input("> ")
    salidas = salas[aqui]["salidas"]
    if orden == "salir":
        print("¡Adiós!")
        break
    elif orden in salidas:
        aqui = salidas[orden]
        describir(aqui)
    elif orden == "mirar":
        describir(aqui)
    elif orden == "tomar":
        if aqui == galleta_en:
            tiene_galleta = True
            galleta_en = ""
            print("Tomas la galleta.")
        else:
            print("Aquí no hay galleta.")
    elif orden in ["norte", "sur",
                   "este", "oeste"]:
        print(f"No puedes ir al {orden}.")
    else:
        print("Perdona, no te entiendo.")
    if aqui == "aula 14" and tiene_galleta:
        print("Option se come la galleta.",
              "¡Has ganado!")
        break
