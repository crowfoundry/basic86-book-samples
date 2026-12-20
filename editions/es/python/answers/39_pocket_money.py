# La cuenta de la paga de Edgar.
class Cuenta:
    def __init__(self, dueno, saldo=0):
        self.dueno = dueno
        self.saldo = saldo  # en céntimos

    def ingresar(self, centimos):
        self.saldo += centimos

    def gastar(self, centimos):
        if centimos > self.saldo:
            print("No llega para",
                  f"{centimos} c")
            return
        self.saldo -= centimos

    def __str__(self):
        return (f"{self.dueno}: "
                + f"{self.saldo} c")


cuenta = Cuenta("Edgar", 500)
print(cuenta)
cuenta.gastar(120)
print(cuenta)
cuenta.gastar(400)
print(cuenta)
cuenta.ingresar(250)
print(cuenta)
