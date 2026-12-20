# Anni da cane: input dà sempre testo, quindi
# l'età diventa un numero con int().
nome = input("Nome del cane? ")
eta = int(input("Età? "))

print(nome, "ha", eta, "anni da persona e",
      eta * 7, "anni da cane.")
print("L'anno prossimo:", (eta + 1) * 7)
