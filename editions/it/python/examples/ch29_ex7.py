def aggiungi(articolo, borsa=None):
    if borsa is None:
        borsa = []
    borsa.append(articolo)
    return borsa

print(aggiungi("mela"))
print(aggiungi("pera"))
