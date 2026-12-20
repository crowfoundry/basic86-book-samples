# La macchina del giornalino: entra il Club
# Markup, esce l'HTML.
paragrafo = []  # righe del paragrafo aperto
voci = []       # voci dell'elenco aperto


def proteggi(testo):
    # prima la &, se no &lt; diventa &amp;lt;
    testo = testo.replace("&", "&amp;")
    testo = testo.replace("<", "&lt;")
    return testo.replace(">", "&gt;")


def grassetto(testo):
    # fra il 1º e il 2º * è grassetto,
    # fra il 3º e il 4º, e così via
    parti = testo.split("*")
    risultato = parti[0]
    for i in range(1, len(parti)):
        tag = "<b>" if i % 2 == 1 else "</b>"
        risultato += tag + parti[i]
    return risultato


def formatta(testo):
    return grassetto(proteggi(testo))


def chiudi():
    """Chiude un paragrafo o un elenco."""
    if len(paragrafo) > 0:
        testo = formatta(" ".join(paragrafo))
        print(f"<p>{testo}</p>")
        paragrafo.clear()  # la stessa lista
    if len(voci) > 0:
        print("<ul>")
        for voce in voci:
            testo = formatta(voce)
            print(f"  <li>{testo}</li>")
        print("</ul>")
        voci.clear()


while True:
    try:
        riga = input()
    except EOFError:
        break
    if riga == "":
        chiudi()
    elif riga.startswith("# "):
        chiudi()
        print(f"<h1>{formatta(riga[2:])}</h1>")
    elif riga.startswith("## "):
        chiudi()
        print(f"<h2>{formatta(riga[3:])}</h2>")
    elif riga.startswith("- "):
        if len(paragrafo) > 0:
            chiudi()
        voci.append(riga[2:])
    else:
        if len(voci) > 0:
            chiudi()
        paragrafo.append(riga)
chiudi()  # può finire dentro un elenco
