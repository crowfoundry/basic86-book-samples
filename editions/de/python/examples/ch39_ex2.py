def maskieren(text):
    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    return text.replace(">", "&gt;")

def fett(text):
    teile = text.split("*")
    ergebnis = teile[0]
    for i in range(1, len(teile)):
        tag = "<b>" if i % 2 == 1 else "</b>"
        ergebnis += tag + teile[i]
    return ergebnis

in_liste = False
while True:
    try:
        zeile = input()
    except EOFError:
        break
    text = fett(maskieren(zeile))
    if zeile.startswith("- "):
        if not in_liste:
            print("<ul>")
            in_liste = True
        print(f"  <li>{text[2:]}</li>")
        continue
    if in_liste:
        print("</ul>")
        in_liste = False
    if zeile.startswith("# "):
        print(f"<h1>{text[2:]}</h1>")
    elif zeile != "":
        print(f"<p>{text}</p>")
