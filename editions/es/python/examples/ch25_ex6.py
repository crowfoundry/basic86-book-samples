salas = {
    "pasillo": {"norte": "biblioteca"},
    "biblioteca": {"sur": "pasillo",
                   "este": "almacén"},
    "almacén": {"oeste": "biblioteca"},
}
aqui = "pasillo"
while True:
    print("Estás en:", aqui)
    orden = input("> ")
    if orden == "salir":
        break
    puertas = salas[aqui]
    if orden in puertas:
        aqui = puertas[orden]
    else:
        print("No hay puerta al", orden + ".")
