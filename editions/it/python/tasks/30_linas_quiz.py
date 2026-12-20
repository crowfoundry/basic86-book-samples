# MISSIONE: Il quiz di Lina
# PUNTI: 15
# LIBRO: 23
# OBIETTIVO: Fai a Lina le quattro somme della lista, leggi le sue risposte, dille
# se sono giuste o sbagliate (con la risposta giusta) e stampa il
# punteggio.
# INPUT:
# 7
# 10
# 4
# 12
# FINE
# ATTESO:
# 3 + 4 = Giusto!
# 2 x 5 = Giusto!
# 10 - 7 = Sbagliato, fa 3.
# 6 + 6 = Giusto!
# Punteggio: 3 su 4
# FINE
# Il quiz di Lina
domande = ["3 + 4", "2 x 5", "10 - 7", "6 + 6"]
risposte = [7, 10, 3, 12]

punteggio = 0
tentativo = int(input(domande[0] + " = "))
if tentativo == risposte[0]:
    print("Giusto!")
# TODO: fai tutte e quattro le domande con un
# ciclo, di' che cosa è sbagliato e stampa il
# punteggio.
