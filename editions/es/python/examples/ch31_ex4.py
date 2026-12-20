class Perro:
    patas = 4

    def __init__(self, nombre, aqui):
        self.nombre = nombre
        self.aqui = aqui

    def esta_aqui(self):
        return self.aqui

    def saludar(self):
        if self.esta_aqui():
            return f"¡{self.nombre} está aquí!"
        return None

option = Perro("Option", False)
print(option.patas, "patas:", option.saludar())
option.aqui = True
print(option.saludar())
