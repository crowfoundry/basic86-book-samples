# MISSIONE: La cassa prudente
# PUNTI: 15
# LIBRO: 33
# OBIETTIVO: Leggi sei righe di prezzi. Trasforma ciascuna in un int dentro try; i
# prezzi negativi sollevano un tuo ValueError("prezzo negativo").
# Segnala le righe sbagliate con il motivo, somma quelle buone e stampa
# il più caro.
# INPUT:
# 85
# 8O
# 120
#
# -30
# 45
# FINE
# ATTESO:
# Riga 2: '8O' non è un prezzo (invalid literal for int() with base 10: '8O')
# Riga 4: '' non è un prezzo (invalid literal for int() with base 10: '')
# Riga 5: '-30' non è un prezzo (prezzo negativo)
# 3 prezzi, totale 250 cent
# Il più caro: 120 cent
# FINE
# La cassa prudente
prezzi = []
for numero in range(1, 7):
    riga = input()
    # TODO: prendi il ValueError, rifiuta i prezzi
    # negativi e segnala le righe sbagliate.
    prezzi.append(int(riga))

print(f"{len(prezzi)} prezzi, totale {sum(prezzi)} cent")
print(f"Il più caro: {max(prezzi)} cent")
