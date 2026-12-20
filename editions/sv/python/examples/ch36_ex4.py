def forskjut(text, k):
    resultat = ""
    for tecken in text:
        if "a" <= tecken <= "z":
            plats = ord(tecken) - ord("a")
            plats = (plats + k) % 26
            tecken = chr(plats + ord("a"))
        resultat += tecken
    return resultat

hemligt = forskjut("vi ses efter klubben", 3)
print(hemligt)
print(forskjut(hemligt, -3))
