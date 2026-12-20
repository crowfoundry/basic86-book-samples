class ErrorCalculo(Exception):
    pass

def piezas(texto):
    resultado = []
    numero = ""
    for pos, car in enumerate(texto + " ", 1):
        if "0" <= car <= "9":
            numero += car
            continue
        if numero != "":
            resultado.append(int(numero))
            numero = ""
        if car in "+-*/()":
            resultado.append(car)
        elif car != " ":
            donde = f"en la posición {pos}"
            raise ErrorCalculo(
                f"{car!r} inesperado {donde}")
    return resultado

class Analizador:
    def __init__(self, texto):
        self.piezas = piezas(texto) + [None]
        self.pos = 0

    def mirar(self):
        return self.piezas[self.pos]

    def tomar(self):
        self.pos += 1
        return self.piezas[self.pos - 1]

    def expresion(self):
        valor = self.termino()
        while self.mirar() in ("+", "-"):
            if self.tomar() == "+":
                valor += self.termino()
            else:
                valor -= self.termino()
        return valor

    def termino(self):
        valor = self.factor()
        while self.mirar() in ("*", "/"):
            if self.tomar() == "*":
                valor *= self.factor()
                continue
            divisor = self.factor()
            if divisor == 0:
                motivo = "división por cero"
                raise ErrorCalculo(motivo)
            valor /= divisor
        return valor

    def factor(self):
        cosa = self.tomar()
        if isinstance(cosa, int):
            return cosa
        if cosa == "-":
            return -self.factor()
        if cosa == "(":
            valor = self.expresion()
            if self.tomar() != ")":
                raise ErrorCalculo("falta )")
            return valor
        raise ErrorCalculo("falta un número")

def calcular(texto):
    analizador = Analizador(texto)
    valor = analizador.expresion()
    if analizador.mirar() is not None:
        raise ErrorCalculo(
            "Texto inesperado "
            "tras el cálculo")
    return valor

while True:
    try:
        linea = input()
    except EOFError:
        break
    try:
        print(linea, "=", calcular(linea))
    except ErrorCalculo as e:
        print(linea, "-> Error:", e)
