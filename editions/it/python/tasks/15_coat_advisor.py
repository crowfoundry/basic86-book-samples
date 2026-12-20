# MISSIONE: Che cosa mi metto?
# PUNTI: 10
# LIBRO: 14
# OBIETTIVO: Leggi la temperatura e se piove (sì o no). Sotto i 5: cappotto; sotto
# i 13: giacca; altrimenti maglietta. Se piove, aggiungi "e ombrello".
# Stampa la temperatura, pioggia o asciutto, e il consiglio.
# INPUT:
# 12
# sì
# FINE
# ATTESO:
# 12 gradi, pioggia: giacca e ombrello.
# FINE
# Che cosa mi metto?
temperatura = int(input())
piove = input() == "sì"

if temperatura < 5:
    consiglio = "cappotto"
else:
    consiglio = "maglietta"
# TODO: una giacca sotto i 13, e l'ombrello
# quando piove.

tempo = "pioggia" if piove else "asciutto"
print(f"{temperatura} gradi, {tempo}:", consiglio + ".")
