# Le code secret, prouvé avec des assert.
def decaler(texte, k):
    """Décale chaque minuscule de k places."""
    resultat = ""
    for c in texte:
        if "a" <= c <= "z":
            place = ord(c) - ord("a")  # 0..25
            place = (place + k) % 26
            resultat += chr(place + ord("a"))
        else:
            resultat += c  # pas une minuscule
    return resultat


assert decaler("abc", 1) == "bcd", "un mot"
assert decaler("xyz", 3) == "abc", "le tour"
assert decaler("a b", 1) == "b c", "une espace"
code = decaler("option", 5)
assert decaler(code, -5) == "option", "retour"
print("Les 4 vérifications passent.")

mot = "od erxloorluh hvw wrxmrxuv lqwhuglwh"
print(decaler(mot, -3))
