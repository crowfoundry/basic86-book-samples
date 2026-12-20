# MISSIONE: A turno
# PUNTI: 15
# LIBRO: 34
# OBIETTIVO: Pia deve lavorare tre ferri, Edgar disegnare due pixel e Lina vuole
# dire quattro volte «Ancora!». Assegna un turno a ciascun generatore e
# stampa quello che fa. Quando segnala StopIteration, toglilo dalla
# coda. Quanti turni hanno fatto in tutto?
# ATTESO:
# Pia lavora il ferro 1
# Edgar disegna il pixel 1
# Lina dice ancora 1
# Pia lavora il ferro 2
# Edgar disegna il pixel 2
# Lina dice ancora 2
# Pia lavora il ferro 3
# Lina dice ancora 3
# Lina dice ancora 4
# Tutto fatto dopo 9 turni
# FINE
# Tre lavori fanno a turno
def lavora(ferri):
    for ferro in range(1, ferri + 1):
        yield f"Pia lavora il ferro {ferro}"


# TODO: disegna(pixel) e ancora(volte), come lavora.

coda = [lavora(3)]
turni = 0
# TODO: prendi il primo lavoro, dagli un turno con
# next(), e rimettilo in fondo alla coda, a meno
# che non abbia finito (StopIteration).
print(f"Tutto fatto dopo {turni} turni")
