def escapar(texto):
    texto = texto.replace("&", "&amp;")
    texto = texto.replace("<", "&lt;")
    return texto.replace(">", "&gt;")

def negrita(texto):
    partes = texto.split("*")
    resultado = partes[0]
    for i in range(1, len(partes)):
        marca = "<b>" if i % 2 == 1 else "</b>"
        resultado += marca + partes[i]
    return resultado

en_lista = False
while True:
    try:
        linea = input()
    except EOFError:
        break
    texto = negrita(escapar(linea))
    if linea.startswith("- "):
        if not en_lista:
            print("<ul>")
            en_lista = True
        print(f"  <li>{texto[2:]}</li>")
        continue
    if en_lista:
        print("</ul>")
        en_lista = False
    if linea.startswith("# "):
        print(f"<h1>{texto[2:]}</h1>")
    elif linea != "":
        print(f"<p>{texto}</p>")
