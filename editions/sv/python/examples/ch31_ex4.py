class Hund:
    ben = 4

    def __init__(self, namn, har):
        self.namn = namn
        self.har = har

    def ar_har(self):
        return self.har

    def halsa(self):
        if self.ar_har():
            return self.namn + " är här!"
        return None

option = Hund("Option", False)
print(option.ben, "ben:", option.halsa())
option.har = True
print(option.halsa())
