def proteggi(testo):
    testo = testo.replace("&", "&amp;")
    testo = testo.replace("<", "&lt;")
    return testo.replace(">", "&gt;")

def grassetto(testo):
    parti = testo.split("*")
    risultato = parti[0]
    for i in range(1, len(parti)):
        tag = "<b>" if i % 2 == 1 else "</b>"
        risultato += tag + parti[i]
    return risultato

in_lista = False
while True:
    try:
        riga = input()
    except EOFError:
        break
    testo = grassetto(proteggi(riga))
    if riga.startswith("- "):
        if not in_lista:
            print("<ul>")
            in_lista = True
        print(f"  <li>{testo[2:]}</li>")
        continue
    if in_lista:
        print("</ul>")
        in_lista = False
    if riga.startswith("# "):
        print(f"<h1>{testo[2:]}</h1>")
    elif riga != "":
        print(f"<p>{testo}</p>")
