# La máquina del boletín: entra Marcado del
# Club, sale HTML.
# lo que está abierto: las líneas del párrafo
# y los elementos de la lista
parrafo = []
elementos = []


def escapar(texto):
    # & primero, o &lt; acabaría en &amp;lt;
    texto = texto.replace("&", "&amp;")
    texto = texto.replace("<", "&lt;")
    return texto.replace(">", "&gt;")


def negrita(texto):
    # entre el 1.º y el 2.º * va en negrita,
    # entre el 3.º y el 4.º, y así sigue
    partes = texto.split("*")
    resultado = partes[0]
    for i in range(1, len(partes)):
        if i % 2 == 1:
            etiqueta = "<b>"
        else:
            etiqueta = "</b>"
        resultado += etiqueta + partes[i]
    return resultado


def en_linea(texto):
    return negrita(escapar(texto))


def cerrar():
    """Cierra el párrafo o la lista abierta."""
    if len(parrafo) > 0:
        texto = en_linea(" ".join(parrafo))
        print(f"<p>{texto}</p>")
        parrafo.clear()  # vacía, misma lista
    if len(elementos) > 0:
        print("<ul>")
        for elemento in elementos:
            texto = en_linea(elemento)
            print(f"  <li>{texto}</li>")
        print("</ul>")
        elementos.clear()


while True:
    try:
        linea = input()
    except EOFError:
        break
    if linea == "":
        cerrar()
    elif linea.startswith("# "):
        cerrar()
        texto = en_linea(linea[2:])
        print(f"<h1>{texto}</h1>")
    elif linea.startswith("## "):
        cerrar()
        texto = en_linea(linea[3:])
        print(f"<h2>{texto}</h2>")
    elif linea.startswith("- "):
        if len(parrafo) > 0:
            cerrar()
        elementos.append(linea[2:])
    else:
        if len(elementos) > 0:
            cerrar()
        parrafo.append(linea)
cerrar()  # el texto puede acabar en una lista
