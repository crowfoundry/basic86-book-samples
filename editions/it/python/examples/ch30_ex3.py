def crea_contatore():
    numero = 0
    def prossimo_numero():
        numero = numero + 1
        return numero
    return prossimo_numero

macchina = crea_contatore()
print(macchina())
