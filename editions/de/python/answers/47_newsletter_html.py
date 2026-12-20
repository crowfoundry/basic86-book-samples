# Die Clubnachrichten-Maschine: Club-Markup
# hinein, HTML heraus.
absatz = []    # Zeilen des offenen Absatzes
eintraege = []  # Einträge der offenen Liste


def maskieren(text):
    # & zuerst, sonst würde &lt; zu &amp;lt;
    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    return text.replace(">", "&gt;")


def fett(text):
    # zwischen dem 1. und 2. * ist fett,
    # zwischen dem 3. und 4. auch, und so fort
    teile = text.split("*")
    ergebnis = teile[0]
    for i in range(1, len(teile)):
        tag = "<b>" if i % 2 == 1 else "</b>"
        ergebnis += tag + teile[i]
    return ergebnis


def inline(text):
    return fett(maskieren(text))


def schliessen():
    """Beendet einen offenen Absatz oder eine
    offene Liste."""
    if len(absatz) > 0:
        text = inline(" ".join(absatz))
        print(f"<p>{text}</p>")
        absatz.clear()  # leer, dieselbe Liste
    if len(eintraege) > 0:
        print("<ul>")
        for eintrag in eintraege:
            li = inline(eintrag)
            print(f"  <li>{li}</li>")
        print("</ul>")
        eintraege.clear()


while True:
    try:
        zeile = input()
    except EOFError:
        break
    if zeile == "":
        schliessen()
    elif zeile.startswith("# "):
        schliessen()
        print(f"<h1>{inline(zeile[2:])}</h1>")
    elif zeile.startswith("## "):
        schliessen()
        print(f"<h2>{inline(zeile[3:])}</h2>")
    elif zeile.startswith("- "):
        if len(absatz) > 0:
            schliessen()
        eintraege.append(zeile[2:])
    else:
        if len(eintraege) > 0:
            schliessen()
        absatz.append(zeile)
schliessen()  # endet der Text in einer Liste?
