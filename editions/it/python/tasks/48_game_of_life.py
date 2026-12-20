# MISSIONE: Il Gioco della vita
# PUNTI: 20
# LIBRO: 40
# OBIETTIVO: Su una griglia di 40 per 25 cellule (4 per 4 pixel ciascuna), comincia
# con l'aliante, il lampeggiatore e il blocco del file della missione. A
# ogni generazione: una cellula viva con 2 o 3 vicine vive resta viva,
# una cellula morta con esattamente 3 nasce, e tutto il resto muore o
# resta morto (le cellule fuori dalla griglia sono morte). Mostra le
# generazioni da 0 a 40 come fotogrammi (cellule verdi, cornice bianca
# intorno allo schermo) e stampa il numero di cellule vive ogni 10
# generazioni.
# ATTESO:
# Generazione 0: 12 vive
# Generazione 10: 12 vive
# Generazione 20: 12 vive
# Generazione 30: 14 vive
# Generazione 40: 7 vive
# FINE
# Il Gioco della vita
import zm801

LARGHEZZA = 40
ALTEZZA = 25

griglia = [[False] * LARGHEZZA
           for y in range(ALTEZZA)]
# un aliante (striscia in giù a destra),
# un lampeggiatore e un blocco
inizio = [(3, 2), (4, 3), (2, 4), (3, 4),
          (4, 4), (31, 5), (32, 5), (33, 5),
          (7, 13), (8, 13), (7, 14), (8, 14)]
for x, y in inizio:
    griglia[y][x] = True


def vicini(griglia, x, y):
    """Le cellule vive intorno a (x, y)."""
    # TODO: conta le otto celle intorno,
    # saltando quelle fuori dalla griglia.
    return 0


def passo(griglia):
    """La generazione dopo, griglia nuova."""
    # TODO: costruisci una griglia nuova con le tre
    # regole.
    return griglia


zm801.screen()
for generazione in range(41):
    if generazione > 0:
        griglia = passo(griglia)
    # TODO: disegna le cellule e la cornice, show().
    if generazione % 10 == 0:
        vive = sum(riga.count(True) for riga in griglia)
        print(f"Generazione {generazione}: {vive} vive")
