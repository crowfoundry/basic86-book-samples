def verschiebung(text, k):
    ergebnis = ""
    for z in text:
        if "a" <= z <= "z":
            stelle = ord(z) - ord("a")
            stelle = (stelle + k) % 26
            z = chr(stelle + ord("a"))
        ergebnis += z
    return ergebnis

geheim = verschiebung("bis donnerstag", 3)
print(geheim)
print(verschiebung(geheim, -3))
