# RETO: La cuenta de la paga
# PUNTOS: 10
# LIBRO: 31
# OBJETIVO: Escribe una clase Cuenta con un dueño y un saldo en céntimos,
# ingresar(centimos), gastar(centimos), que se niega cuando no hay
# bastante, y __str__. Ejecuta la semana del programa inicial.
# ESPERADO:
# Edgar: 500 c
# Edgar: 380 c
# No llega para 400 c
# Edgar: 380 c
# Edgar: 630 c
# FIN
# La cuenta de la paga de Edgar
class Cuenta:
    def __init__(self, dueno, saldo=0):
        self.dueno = dueno
        self.saldo = saldo

    # POR HACER: ingresar, gastar (se niega cuando
    # no hay bastante) y __str__.


cuenta = Cuenta("Edgar", 500)
print(cuenta)
cuenta.gastar(120)
print(cuenta)
cuenta.gastar(400)
print(cuenta)
cuenta.ingresar(250)
print(cuenta)
