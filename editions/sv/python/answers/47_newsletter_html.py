# Nyhetsbrevsmaskinen: Klubbmärkning in,
# HTML ut.
stycke = []  # raderna i det öppna stycket
saker = []   # sakerna i den öppna listan


def skydda(text):
    # & först, annars blir &lt; till &amp;lt;
    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    return text.replace(">", "&gt;")


def fet(text):
    # mellan 1:a och 2:a * är fetstil,
    # mellan 3:e och 4:e, och så vidare
    delar = text.split("*")
    resultat = delar[0]
    for i in range(1, len(delar)):
        tagg = "<b>" if i % 2 == 1 else "</b>"
        resultat += tagg + delar[i]
    return resultat


def i_raden(text):
    return fet(skydda(text))


def stang():
    """Avslutar öppet stycke eller lista."""
    if len(stycke) > 0:
        text = i_raden(" ".join(stycke))
        print(f"<p>{text}</p>")
        stycke.clear()  # tom, samma lista
    if len(saker) > 0:
        print("<ul>")
        for sak in saker:
            print(f"  <li>{i_raden(sak)}</li>")
        print("</ul>")
        saker.clear()


while True:
    try:
        textrad = input()
    except EOFError:
        break
    if textrad == "":
        stang()
    elif textrad.startswith("# "):
        stang()
        rubrik = i_raden(textrad[2:])
        print(f"<h1>{rubrik}</h1>")
    elif textrad.startswith("## "):
        stang()
        rubrik = i_raden(textrad[3:])
        print(f"<h2>{rubrik}</h2>")
    elif textrad.startswith("- "):
        if len(stycke) > 0:
            stang()
        saker.append(textrad[2:])
    else:
        if len(saker) > 0:
            stang()
        stycke.append(textrad)
stang()  # texten kan sluta inuti en lista
