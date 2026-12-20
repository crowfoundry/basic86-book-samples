# Il detective delle parole: parole, la più
# lunga, quelle uguali al contrario, vocali.
frase = ("Pia ama il radar e Option ama "
         + "il suo osso a mezzogiorno")
parole = frase.split()
print("Parole:", len(parole))

piu_lunga = ""
for parola in parole:
    if len(parola) > len(piu_lunga):
        piu_lunga = parola
print("La più lunga:", piu_lunga)

uguali = []
for parola in parole:
    # [::-1] legge la parola al contrario
    if (len(parola) > 1
            and parola == parola[::-1]):
        uguali.append(parola)
print("Uguali al contrario:", " ".join(uguali))

vocali = 0
for ch in frase.lower():
    if ch in "aeiou":
        vocali = vocali + 1
print("Vocali:", vocali)
