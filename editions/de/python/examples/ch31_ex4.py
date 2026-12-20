class Hund:
    beine = 4

    def __init__(self, name, hier):
        self.name = name
        self.hier = hier

    def ist_da(self):
        return self.hier

    def gruessen(self):
        if self.ist_da():
            return self.name + " ist da!"
        return None

option = Hund("Option", False)
print(option.beine, "Beine:",
      option.gruessen())
option.hier = True
print(option.gruessen())
