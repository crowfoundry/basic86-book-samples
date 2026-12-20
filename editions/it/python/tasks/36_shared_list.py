# MISSIONE: La lista condivisa
# PUNTI: 10
# LIBRO: 28
# OBIETTIVO: Edgar ha copiato la lista della spesa di Pia e ci ha aggiunto la carta
# quadrettata, e adesso ce l'ha anche la lista di Pia. Sistemalo con una
# sola modifica, così ognuno ha la sua lista, e stampa se i due nomi
# indicano la stessa lista.
# ATTESO:
# Pia: filato, ferri
# Edgar: filato, ferri, carta quadrettata
# Stessa lista? False
# FINE
# La lista condivisa
lista_pia = ["filato", "ferri"]
lista_edgar = lista_pia
lista_edgar.append("carta quadrettata")

print("Pia:", ", ".join(lista_pia))
print("Edgar:", ", ".join(lista_edgar))
# TODO: stampa se i due nomi sono su una lista sola.
