class Dog:
    legs = 4

    def __init__(self, name, here):
        self.name = name
        self.here = here

    def is_here(self):
        return self.here

    def greet(self):
        if self.is_here():
            return self.name + " is here!"
        return None

option = Dog("Option", False)
print(option.legs, "legs:", option.greet())
option.here = True
print(option.greet())
