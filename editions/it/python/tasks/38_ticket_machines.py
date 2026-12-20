# MISSIONE: Le biglietterie automatiche
# PUNTI: 15
# LIBRO: 30
# OBIETTIVO: Scrivi crea_macchina(lettera) che restituisce una funzione che dà il
# biglietto successivo (A1, A2, ...) e si ricorda il suo numero. Servi
# due code a turno, poi ordina per tempo i tempi della corsa nei sacchi
# con key=.
# ATTESO:
# A1 B1 A2 A3 B2
# Il più veloce: Lina 41 s
# Ordine: Lina, Edgar, Pia, Benny
# FINE
# Le macchinette dei biglietti
def crea_macchina(lettera):
    numero = 0

    def prossimo_biglietto():
        # TODO: di' a Python che numero è quello
        # della macchina, non un nome nuovo.
        numero += 1
        return lettera + str(numero)

    return prossimo_biglietto


macchina_a = crea_macchina("A")
# TODO: una macchina per la B, e i biglietti
# A1 B1 A2 A3 B2 su una riga.
print(macchina_a())

tempi = [("Pia", 47), ("Edgar", 44),
         ("Benny", 52), ("Lina", 41)]
# TODO: ordina per tempo, stampa il più veloce e
# l'ordine.
