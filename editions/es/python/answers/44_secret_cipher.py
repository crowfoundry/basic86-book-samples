# El cifrado secreto, demostrado con assert.
def desplazar(texto, k):
    """Mueve cada minúscula k puestos."""
    resultado = ""
    for car in texto:
        if "a" <= car <= "z":
            # el puesto de la letra: 0..25
            puesto = ord(car) - ord("a")
            puesto = (puesto + k) % 26
            resultado += chr(puesto + ord("a"))
        else:
            resultado += car  # no es minúscula
    return resultado


assert desplazar("abc", 1) == "bcd", "palabra"
assert desplazar("xyz", 3) == "abc", "vuelta"
assert desplazar("a b", 1) == "b c", "espacio"
secreto = desplazar("option", 5)
assert (desplazar(secreto, -5)
        == "option"), "descifrar"
print("Las 4 pruebas han pasado.")

recado = "ho khuylgru vljxh surklelgr"
print(desplazar(recado, -3))
