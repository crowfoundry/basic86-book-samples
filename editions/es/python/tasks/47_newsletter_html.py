# RETO: La máquina del boletín
# PUNTOS: 20
# LIBRO: 39
# OBJETIVO: Traduce el Marcado del Club a HTML. Una línea que empieza por "# " es
# <h1>, "## " es <h2>, las líneas con "- " forman una <ul> con elementos
# <li>, y las demás líneas se juntan en un <p> hasta una línea en
# blanco. *palabra* se convierte en <b>palabra</b>, y & < > se
# convierten en &amp; &lt; &gt;. Lee hasta que se acabe la entrada.
# ENTRADA:
# # Noticias del club
#
# El ZM-801 ya sabe *dibujar*.
# Ven el jueves.
#
# ## Trae
# - lana
# - papel cuadriculado
# - galletas para Option
#
# Té & galletas <después> del club.
# FIN
# ESPERADO:
# <h1>Noticias del club</h1>
# <p>El ZM-801 ya sabe <b>dibujar</b>. Ven el jueves.</p>
# <h2>Trae</h2>
# <ul>
#   <li>lana</li>
#   <li>papel cuadriculado</li>
#   <li>galletas para Option</li>
# </ul>
# <p>Té &amp; galletas &lt;después&gt; del club.</p>
# FIN
# La máquina del boletín
while True:
    try:
        linea = input()
    except EOFError:
        break
    if linea.startswith("# "):
        print(f"<h1>{linea[2:]}</h1>")
    # POR HACER: títulos ##, listas, párrafos
    # unidos hasta una línea en blanco, *negrita*
    # y & < >.
