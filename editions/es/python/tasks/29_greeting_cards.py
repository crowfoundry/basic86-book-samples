# RETO: Tarjetas de felicitación
# PUNTOS: 10
# LIBRO: 22
# OBJETIVO: Escribe ficha(nombre, remitente="tu club", ancho=24), que imprime una
# tarjeta con marco y tres líneas centradas. Llámala de tres maneras:
# solo con un nombre, con remitente= y con ancho=.
# ESPERADO:
# +----------------------+
# |    ¡Felicidades!     |
# |        ¡Lina!        |
# |      de tu club      |
# +----------------------+
# +----------------------+
# |    ¡Felicidades!     |
# |       ¡Option!       |
# |       de Edgar       |
# +----------------------+
# +--------------+
# |¡Felicidades! |
# |    ¡Pía!     |
# |  de tu club  |
# +--------------+
# FIN
# Tarjetas de felicitación
def ficha(nombre):
    # POR HACER: añade remitente y ancho con
    # valores por defecto, y centra las tres
    # líneas.
    print("+----------------------+")
    print("|" + "¡Felicidades!" + "|")
    print("|" + "¡" + nombre + "!" + "|")
    print("|" + "de tu club" + "|")
    print("+----------------------+")


ficha("Lina")
# POR HACER: una tarjeta para Option de parte
# de Edgar, y otra para Pía de 16 de ancho.
