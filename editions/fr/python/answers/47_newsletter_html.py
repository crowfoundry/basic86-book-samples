# La machine à journal : du Balisage du club
# entre, du HTML sort.
paragraphe = []  # lignes du paragraphe ouvert
elements = []    # éléments de la liste ouverte


def echapper(texte):
    # & d'abord, sinon &lt; donnerait &amp;lt;
    texte = texte.replace("&", "&amp;")
    texte = texte.replace("<", "&lt;")
    return texte.replace(">", "&gt;")


def gras(texte):
    # entre la 1re et la 2e * c'est du gras,
    # entre la 3e et la 4e aussi, etc.
    morceaux = texte.split("*")
    resultat = morceaux[0]
    for i in range(1, len(morceaux)):
        b = "<b>" if i % 2 == 1 else "</b>"
        resultat += b + morceaux[i]
    return resultat


def en_ligne(texte):
    return gras(echapper(texte))


def fermer():
    """Termine un paragraphe ou une liste."""
    if len(paragraphe) > 0:
        texte = en_ligne(" ".join(paragraphe))
        print(f"<p>{texte}</p>")
        paragraphe.clear()  # vide, même liste
    if len(elements) > 0:
        print("<ul>")
        for element in elements:
            texte = en_ligne(element)
            print(f"  <li>{texte}</li>")
        print("</ul>")
        elements.clear()


while True:
    try:
        ligne = input()
    except EOFError:
        break
    if ligne == "":
        fermer()
    elif ligne.startswith("# "):
        fermer()
        texte = en_ligne(ligne[2:])
        print(f"<h1>{texte}</h1>")
    elif ligne.startswith("## "):
        fermer()
        texte = en_ligne(ligne[3:])
        print(f"<h2>{texte}</h2>")
    elif ligne.startswith("- "):
        if len(paragraphe) > 0:
            fermer()
        elements.append(ligne[2:])
    else:
        if len(elements) > 0:
            fermer()
        paragraphe.append(ligne)
fermer()  # le texte peut finir dans une liste
