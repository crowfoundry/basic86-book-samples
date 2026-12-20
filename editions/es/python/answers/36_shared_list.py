# Dos listas, no dos etiquetas en una lista.
lista_pia = ["lana", "agujas"]
# .copy() hace una lista nueva: la de Edgar
lista_edgar = lista_pia.copy()
lista_edgar.append("papel cuadriculado")

print("Pía:", ", ".join(lista_pia))
print("Edgar:", ", ".join(lista_edgar))
print("¿La misma lista?",
      lista_edgar is lista_pia)
