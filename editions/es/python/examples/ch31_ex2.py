class Miembro:
    def __init__(self, nombre):
        self.nombre = nombre
        self.resueltos = []

    def resolver(self, puntos):
        self.resueltos.append(puntos)

    def total(self):
        return sum(self.resueltos)

edgar = Miembro("Edgar")
edgar.resolver(10)
edgar.resolver(15)
print(edgar.nombre, edgar.total(), "puntos")
