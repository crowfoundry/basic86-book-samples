# Die Geheimschrift, mit asserts bewiesen.
def verschiebung(text, k):
    """Schiebt kleine Buchstaben k weiter."""
    ergebnis = ""
    for z in text:
        if "a" <= z <= "z":
            stelle = ord(z) - ord("a")  # 0..25
            stelle = (stelle + k) % 26
            ergebnis += chr(stelle + ord("a"))
        else:
            ergebnis += z  # sonst unverändert
    return ergebnis


assert verschiebung("abc", 1) == "bcd", "Wort"
assert verschiebung("xyz", 3) == "abc", "Rand"
assert verschiebung("a b", 1) == "b c", "Lücke"
geheim = verschiebung("option", 5)
assert verschiebung(geheim, -5) == "option"
print("Alle 4 Prüfungen bestanden.")

notiz = ("ghu zdvvhunrfkhu lvw lpphu "
         "qrfk yhuerwhq")
print(verschiebung(notiz, -3))
