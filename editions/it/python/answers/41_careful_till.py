# La cassa prudente: le righe sbagliate si
# segnalano, i prezzi buoni si sommano.
prezzi = []
for numero in range(1, 7):
    riga = input()
    try:
        prezzo = int(riga)
        if prezzo < 0:
            perche = "prezzo negativo"
            raise ValueError(perche)
    except ValueError as e:
        print(f"Riga {numero}: {repr(riga)}",
              f"non è un prezzo ({e})")
    else:
        prezzi.append(prezzo)

print(f"{len(prezzi)} prezzi,",
      f"totale {sum(prezzi)} cent")
print(f"Il più caro: {max(prezzi)} cent")
