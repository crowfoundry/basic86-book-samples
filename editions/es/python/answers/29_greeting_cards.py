# Tarjetas de felicitación con valores por
# defecto.
def ficha(nombre, remitente="tu club",
          ancho=24):
    dentro = ancho - 2  # sitio entre las |
    borde = "+" + "-" * dentro + "+"
    arriba = "¡Felicidades!".center(dentro)
    medio = ("¡" + nombre + "!").center(dentro)
    abajo = ("de " + remitente).center(dentro)
    print(borde)
    print("|" + arriba + "|")
    print("|" + medio + "|")
    print("|" + abajo + "|")
    print(borde)


ficha("Lina")
ficha("Option", remitente="Edgar")
ficha("Pía", ancho=16)
