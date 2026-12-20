# Due liste, non due etichette su una lista.
lista_pia = ["filato", "ferri"]
# .copy() crea una lista nuova: quella di Edgar
lista_edgar = lista_pia.copy()
lista_edgar.append("carta quadrettata")

print("Pia:", ", ".join(lista_pia))
print("Edgar:", ", ".join(lista_edgar))
print("Stessa lista?",
      lista_edgar is lista_pia)
