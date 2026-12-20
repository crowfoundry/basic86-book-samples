def crear_contador():
    recuento = 0
    def siguiente_numero():
        recuento = recuento + 1
        return recuento
    return siguiente_numero

maquina = crear_contador()
print(maquina())
