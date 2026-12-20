class TropChaud(Exception):
    pass

def chauffer(degres):
    if degres > 100:
        pourquoi = f"{degres} degrés, salle 14"
        raise TropChaud(pourquoi)
    print("Bouilloire à", degres, "degrés")

for degres in [80, 120]:
    try:
        chauffer(degres)
    except TropChaud:
        print("Coupée ! Le Compilateur !")
        raise
