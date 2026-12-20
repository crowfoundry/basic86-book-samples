def mostrar(bus, minutos, ahora):
    if minutos < 1:
        return f"{bus:>3} ahora"
    if minutos > 20:
        h, m = divmod(ahora + minutos, 60)
        return f"{bus:>3} a las {h}:{m:02d}"
    return f"{bus:>3} en {minutos} min"

ahora = 14 * 60 + 10
for bus, minutos in [(7, 4), (3, 0), (12, 25)]:
    print(mostrar(bus, minutos, ahora))
