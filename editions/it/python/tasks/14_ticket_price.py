# MISSIONE: Prezzi dei biglietti
# PUNTI: 10
# LIBRO: 14
# OBIETTIVO: Leggi un'età e stampa il biglietto del museo: sotto i 7 gratis, da 7 a
# 15 ragazzi 150 cent, da 16 a 64 adulti 300 cent, da 65 in su anziani
# 150 cent. VERIFICA usa il bordo 16.
# INPUT:
# 16
# FINE
# ATTESO:
# Età 16: adulti, 300 cent
# FINE
# Biglietti del museo
eta = int(input())

if eta < 7:
    tipo = "gratis"
    prezzo = 0
else:
    tipo = "ragazzi"
    prezzo = 150
# TODO: aggiungi con elif le strade per adulti
# e anziani.

print(f"Età {eta}: {tipo}, {prezzo} cent")
