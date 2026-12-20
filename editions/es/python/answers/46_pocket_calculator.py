# Una calculadora de bolsillo que lee cuentas:
# primero corta el texto en piezas y luego las
# calcula, con una función por regla.
class ErrorCalculo(Exception):
    pass


def piezas(texto):
    """Números y símbolos, sin espacios."""
    encontradas = []
    numero = ""  # las cifras del número actual
    for i, car in enumerate(texto):
        if "0" <= car <= "9":
            numero += car
            continue
        if numero != "":
            encontradas.append(numero)
            numero = ""
        if car in "+-*/()":
            encontradas.append(car)
        elif car != " ":
            sitio = f"en la posición {i + 1}"
            raise ErrorCalculo(
                f"{car!r} inesperado " + sitio)
    if numero != "":
        encontradas.append(numero)
    return encontradas


def dividir(a, b):
    if b == 0:
        raise ErrorCalculo(
            "división entre cero")
    return a / b


class Analizador:
    def __init__(self, texto):
        self.piezas = piezas(texto)
        self.pos = 0

    def mirar(self):
        """La siguiente pieza ("" al final)."""
        if self.pos < len(self.piezas):
            return self.piezas[self.pos]
        return ""

    def tomar(self):
        pieza = self.mirar()
        self.pos += 1
        return pieza

    def expresion(self):
        """Términos unidos por + o -."""
        valor = self.termino()
        while self.mirar() in ["+", "-"]:
            if self.tomar() == "+":
                valor += self.termino()
            else:
                valor -= self.termino()
        return valor

    def termino(self):
        """Factores unidos por * o /."""
        valor = self.factor()
        while self.mirar() in ["*", "/"]:
            signo = self.tomar()
            derecha = self.factor()
            if signo == "*":
                valor *= derecha
            else:
                valor = dividir(valor, derecha)
        return valor

    def factor(self):
        """Un número, un menos y un factor, o
        una expresión entre paréntesis."""
        pieza = self.tomar()
        if pieza == "-":
            return -self.factor()
        if pieza == "(":
            valor = self.expresion()
            if self.tomar() != ")":
                raise ErrorCalculo(
                    "falta un )")
            return valor
        if (pieza != ""
                and "0" <= pieza[0] <= "9"):
            return int(pieza)
        raise ErrorCalculo("falta un número")


def calcular(texto):
    analizador = Analizador(texto)
    valor = analizador.expresion()
    if analizador.mirar() != "":
        raise ErrorCalculo(
            "Texto inesperado "
            "tras el cálculo")
    return valor


while True:
    try:
        linea = input()
    except EOFError:
        break  # no hay más cuentas
    try:
        valor = calcular(linea)
    except ErrorCalculo as e:
        print(linea, "-> Error:", e)
        continue
    if valor == int(valor):
        valor = int(valor)  # 93.0 sale como 93
    print(linea, "=", valor)
