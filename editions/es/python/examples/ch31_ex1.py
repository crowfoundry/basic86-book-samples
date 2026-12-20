class Miembro:
    def __init__(self, nombre):
        self.nombre = nombre
        self.puntos = 0

pia = Miembro("Pía")
edgar = Miembro("Edgar")
edgar.puntos = 15
print(pia.nombre, pia.puntos)
print(edgar.nombre, edgar.puntos)
