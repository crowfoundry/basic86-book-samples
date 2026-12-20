# MISSIONE: Il bosco
# PUNTI: 10
# LIBRO: 20
# OBIETTIVO: Scrivi disegna_albero(x, altezza): un tronco arancione largo 4 che
# sale dal prato (y = 90) per altezza pixel, e in cima un cerchio verde
# pieno di raggio 8. Pianta cinque alberi a x = 20, 50, 80, 110 e 140
# con altezze 20, 30, 25, 35 e 15, poi stampa quanti sono.
# ATTESO:
# 5 alberi piantati
# FINE
# Il bosco di Edgar
import zm801

zm801.screen()
# un albero, scritto a mano
zm801.rect(18, 70, 4, 20, 6, fill=True)
zm801.circle(20, 70, 8, 2, fill=True)
# TODO: trasforma l'albero in
# disegna_albero(x, altezza) e pianta con lei
# tutti e cinque gli alberi.
print("1 albero piantato")
