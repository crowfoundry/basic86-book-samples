# MISSIONE: Tavola di verità
# PUNTI: 10
# LIBRO: 13
# OBIETTIVO: Stampa la tavola di verità di and e or per tutte e quattro le coppie
# di True e False, in colonne allineate. Usa str() prima di riempire con
# gli spazi: f"{str(a):<6}", perché un bool riempito direttamente viene
# stampato come 1 o 0.
# ATTESO:
# a     b     and   or
# True  True  True  True
# True  False False True
# False True  False True
# False False False False
# FINE
# La tavola di verità di and e or
print(f"{'a':<6}{'b':<6}{'and':<6}or")
a = True
b = True
print(f"{str(a):<6}{str(b):<6}{str(a and b):<6}{a or b}")
# TODO: le altre tre coppie.
