def decaler(texte, k):
    resultat = ""
    for c in texte:
        if "a" <= c <= "z":
            place = ord(c) - ord("a")
            place = (place + k) % 26
            c = chr(place + ord("a"))
        resultat += c
    return resultat

secret = decaler("rendez-vous jeudi", 3)
print(secret)
print(decaler(secret, -3))
