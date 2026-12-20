# MISSIONE: Anni da cane
# PUNTI: 10
# LIBRO: 12
# OBIETTIVO: Chiedi il nome e l’età di un cane. Per questo esercizio, ogni anno del
# calendario vale sette anni da cane. Mostra il risultato per quest’anno
# e per l’anno prossimo. La verifica fornisce le proprie risposte:
# presta attenzione anche al testo delle domande.
# INPUT:
# Option
# 4
# FINE
# ATTESO:
# Nome del cane? Età? Option ha 4 anni da persona e 28 anni da cane.
# L'anno prossimo: 35
# FINE
# Anni da cane
nome = input("Nome del cane? ")
eta = input("Età? ")
# TODO: perché qui 4 per 7 non fa 28? Sistemalo,
# poi stampa anche gli anni da cane dell'anno
# prossimo.
print(nome, "ha", eta, "anni da persona e",
      eta * 7, "anni da cane.")
