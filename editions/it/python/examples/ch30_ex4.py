def crea_contatore():
    numero = 0
    def prossimo_numero():
        nonlocal numero
        numero += 1
        return numero
    return prossimo_numero

truccabimbi = crea_contatore()
gioco = crea_contatore()
print(truccabimbi(), truccabimbi())
print(gioco(), truccabimbi())
