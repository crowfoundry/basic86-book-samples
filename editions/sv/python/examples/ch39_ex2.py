def skydda(text):
    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    return text.replace(">", "&gt;")

def fet(text):
    delar = text.split("*")
    resultat = delar[0]
    for i in range(1, len(delar)):
        tagg = "<b>" if i % 2 == 1 else "</b>"
        resultat += tagg + delar[i]
    return resultat

i_lista = False
while True:
    try:
        textrad = input()
    except EOFError:
        break
    text = fet(skydda(textrad))
    if textrad.startswith("- "):
        if not i_lista:
            print("<ul>")
            i_lista = True
        print(f"  <li>{text[2:]}</li>")
        continue
    if i_lista:
        print("</ul>")
        i_lista = False
    if textrad.startswith("# "):
        print(f"<h1>{text[2:]}</h1>")
    elif textrad != "":
        print(f"<p>{text}</p>")
