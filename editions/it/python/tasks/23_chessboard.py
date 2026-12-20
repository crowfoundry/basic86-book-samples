# MISSIONE: La scacchiera
# PUNTI: 10
# LIBRO: 19
# OBIETTIVO: Disegna una scacchiera 8 per 8 di quadretti da 10 pixel che parte da
# (40, 10), bianco dove (riga + colonna) % 2 == 0 e nero altrimenti, con
# una cornice arancione intorno. Stampa quanti quadretti bianchi hai
# disegnato.
# ATTESO:
# Quadretti bianchi: 32
# FINE
# Una scacchiera
import zm801

zm801.screen()
bianchi = 0
for riga in range(8):
    # TODO: un ciclo per le colonne, e un quadretto
    # bianco dove (riga + colonna) % 2 == 0.
    zm801.rect(40, 10 + riga * 10, 10, 10, 15, fill=True)
zm801.rect(39, 9, 82, 82, 6)
print("Quadretti bianchi:", bianchi)
