class Cane:
    zampe = 4

    def __init__(self, nome, presente):
        self.nome = nome
        self.presente = presente

    def e_presente(self):
        return self.presente

    def saluta(self):
        if self.e_presente():
            return self.nome + " è qui!"
        return None

option = Cane("Option", False)
print(option.zampe, "zampe:", option.saluta())
option.presente = True
print(option.saluta())
