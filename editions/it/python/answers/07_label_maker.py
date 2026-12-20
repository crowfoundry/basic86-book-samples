# L'etichetta di Option: valori e tipi.
nome = "Option"
eta = 4
peso = 7.5
bravo_cane = True

print("Nome:", nome,
      "(" + type(nome).__name__ + ")")
print("Età:", eta,
      "(" + type(eta).__name__ + ")")
print("Peso:", peso,
      "(" + type(peso).__name__ + ")")
print("Bravo cane:", bravo_cane,
      "(" + type(bravo_cane).__name__ + ")")

# scritta come testo: prima diventa un numero
eta_testo = "4"
print("Età l'anno prossimo:",
      int(eta_testo) + 1)
