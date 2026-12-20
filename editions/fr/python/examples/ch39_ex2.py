def echapper(texte):
    texte = texte.replace("&", "&amp;")
    texte = texte.replace("<", "&lt;")
    return texte.replace(">", "&gt;")

def gras(texte):
    morceaux = texte.split("*")
    resultat = morceaux[0]
    for i in range(1, len(morceaux)):
        b = "<b>" if i % 2 == 1 else "</b>"
        resultat += b + morceaux[i]
    return resultat

dans_liste = False
while True:
    try:
        ligne = input()
    except EOFError:
        break
    texte = gras(echapper(ligne))
    if ligne.startswith("- "):
        if not dans_liste:
            print("<ul>")
            dans_liste = True
        print(f"  <li>{texte[2:]}</li>")
        continue
    if dans_liste:
        print("</ul>")
        dans_liste = False
    if ligne.startswith("# "):
        print(f"<h1>{texte[2:]}</h1>")
    elif ligne != "":
        print(f"<p>{texte}</p>")
