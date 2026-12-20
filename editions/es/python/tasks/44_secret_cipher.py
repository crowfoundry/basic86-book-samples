# RETO: El cifrado secreto
# PUNTOS: 15
# LIBRO: 36
# OBJETIVO: Escribe desplazar(texto, k) para desplazar las letras minúsculas de la
# a a la z. Después de la z se vuelve a la a. Usa cuatro assert para
# comprobar una palabra conocida, el paso de z a a, un espacio y la
# recuperación del texto original. Después descifra la nota del
# Compilador con un desplazamiento de −3.
# ESPERADO:
# Las 4 pruebas han pasado.
# el hervidor sigue prohibido
# FIN
# El cifrado secreto
def desplazar(texto, k):
    """Mueve cada letra de la a a la z k puestos."""
    resultado = ""
    for car in texto:
        # POR HACER: de la z, vuelve a la a, y deja
        # igual lo que quede fuera de la a a la z.
        resultado += chr(ord(car) + k)
    return resultado


assert desplazar("abc", 1) == "bcd", "palabra"
assert desplazar("xyz", 3) == "abc", "vuelta"
# POR HACER: dos assert más, y luego escribe el
# mensaje.
recado = "ho khuylgru vljxh surklelgr"
print(desplazar(recado, -3))
