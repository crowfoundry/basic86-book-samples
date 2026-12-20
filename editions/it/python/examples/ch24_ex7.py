testo = "L'aula 14 apre alle 4"
vocali = 0
cifre = ""
for ch in testo.lower():
    if ch in "aeiou":
        vocali += 1
    elif ch.isdigit():
        cifre = cifre + ch
print("Vocali:", vocali, "cifre:", cifre)
print("Aula".isalpha(), "14".isdigit())
