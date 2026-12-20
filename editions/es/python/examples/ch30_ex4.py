def crear_contador():
    recuento = 0
    def siguiente_numero():
        nonlocal recuento
        recuento += 1
        return recuento
    return siguiente_numero

pintacaras = crear_contador()
juego = crear_contador()
print(pintacaras(), pintacaras())
print(juego(), pintacaras())
