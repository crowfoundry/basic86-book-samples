# MISSIONE: La calcolatrice tascabile
# PUNTI: 20
# LIBRO: 38
# OBIETTIVO: Leggi i conti finché l'input non finisce. Taglia ciascuno in token,
# poi calcolalo con una funzione per ogni regola: espressione (+ -),
# termine (* /), fattore (numero, meno, parentesi). Segnala gli errori
# con un tuo ErroreCalcolo. Stampa i risultati interi senza .0.
# INPUT:
# 2 + 3 * 4
# (2 + 3) * 4
# -3 + 10 / 4
# 100 - 7 * (2 + 3) / 5
# 7 / (2 - 2)
# 2 * (3 + 4
# 3 $ 4
# FINE
# ATTESO:
# 2 + 3 * 4 = 14
# (2 + 3) * 4 = 20
# -3 + 10 / 4 = -0.5
# 100 - 7 * (2 + 3) / 5 = 93
# 7 / (2 - 2) -> Errore: divisione per zero
# 2 * (3 + 4 -> Errore: manca )
# 3 $ 4 -> Errore: '$' inatteso alla posizione 3
# FINE
# Una calcolatrice tascabile
class ErroreCalcolo(Exception):
    pass


def pezzi(testo):
    """Numeri e simboli, senza spazi."""
    # TODO: numeri, + - * / ( ), salta gli spazi, e
    # solleva ErroreCalcolo per tutto il resto.
    return testo.split()


while True:
    try:
        riga = input()
    except EOFError:
        break
    # TODO: calcola il conto con espressione(),
    # termine() e fattore(), e prendi ErroreCalcolo.
    print(riga, "->", pezzi(riga))
