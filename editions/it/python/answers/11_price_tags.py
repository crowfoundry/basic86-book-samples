# Il listino della festa. I prezzi restano in
# centesimi; si divide per 100 solo stampando.
limonata = 85
biscotto = 30
sciarpa = 1200
totale = limonata + biscotto + sciarpa

# :<16 riempie di spazi a destra del nome,
# :>6.2f mette il prezzo a destra
print(f"{'Limonata':<16}{limonata/100:>6.2f}")
print(f"{'Biscotto':<16}{biscotto/100:>6.2f}")
nome = "Sciarpa a maglia"
print(f"{nome:<16}{sciarpa/100:>6.2f}")
print("-" * 22)
print(f"{'Totale':<16}{totale/100:>6.2f}")
