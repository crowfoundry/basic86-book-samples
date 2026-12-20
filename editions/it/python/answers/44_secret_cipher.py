# Il cifrario segreto, provato con assert.
def sposta(testo, k):
    """Sposta ogni lettera minuscola di k."""
    risultato = ""
    for ch in testo:
        if "a" <= ch <= "z":
            posto = ord(ch) - ord("a")  # 0..25
            posto = (posto + k) % 26
            risultato += chr(posto + ord("a"))
        else:
            risultato += ch  # non è minuscola
    return risultato


assert sposta("abc", 1) == "bcd", "parola nota"
assert sposta("xyz", 3) == "abc", "il giro"
assert sposta("a b", 1) == "b c", "uno spazio"
segreto = sposta("option", 5)
assert sposta(segreto, -5) == "option", "via"
print("Tutti e 4 i controlli superati.")

nota = "lo eroolwruh uhvwd ylhwdwr"
print(sposta(nota, -3))
