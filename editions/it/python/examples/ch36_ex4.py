def sposta(testo, k):
    risultato = ""
    for ch in testo:
        if "a" <= ch <= "z":
            posto = ord(ch) - ord("a")
            posto = (posto + k) % 26
            ch = chr(posto + ord("a"))
        risultato += ch
    return risultato

segreto = sposta("ci vediamo alle quattro", 3)
print(segreto)
print(sposta(segreto, -3))
