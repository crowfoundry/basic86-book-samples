# MISSIONE: La fabbrica di etichette
# PUNTI: 10
# LIBRO: 8
# OBIETTIVO: Prepara l'etichetta di Option: ogni valore con il nome del suo tipo.
# Poi trasforma l'età, scritta come testo, in un numero e aggiungi uno.
# ATTESO:
# Nome: Option (str)
# Età: 4 (int)
# Peso: 7.5 (float)
# Bravo cane: True (bool)
# Età l'anno prossimo: 5
# FINE
# L'etichetta di Option
nome = "Option"
eta = 4
peso = 7.5
bravo_cane = True

print("Nome:", nome, "(" + type(nome).__name__ + ")")
# TODO: lo stesso per eta, peso e bravo_cane.

eta_testo = "4"
# TODO: questa riga si ferma con un TypeError.
# Sistemala.
print("Età l'anno prossimo:", eta_testo + 1)
