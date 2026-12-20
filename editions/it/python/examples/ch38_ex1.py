class ErroreCalcolo(Exception):
    pass

def pezzi(testo):
    risultato = []
    numero = ""
    for pos, ch in enumerate(testo + " ", 1):
        if "0" <= ch <= "9":
            numero += ch
            continue
        if numero != "":
            risultato.append(int(numero))
            numero = ""
        if ch in "+-*/()":
            risultato.append(ch)
        elif ch != " ":
            dove = f"alla posizione {pos}"
            raise ErroreCalcolo(
                f"{ch!r} inatteso {dove}")
    return risultato

class Parser:
    def __init__(self, testo):
        self.elementi = pezzi(testo) + [None]
        self.pos = 0

    def sbircia(self):
        return self.elementi[self.pos]

    def prendi(self):
        self.pos += 1
        return self.elementi[self.pos - 1]

    def espressione(self):
        valore = self.termine()
        while self.sbircia() in ("+", "-"):
            if self.prendi() == "+":
                valore += self.termine()
            else:
                valore -= self.termine()
        return valore

    def termine(self):
        valore = self.fattore()
        while self.sbircia() in ("*", "/"):
            if self.prendi() == "*":
                valore *= self.fattore()
                continue
            divisore = self.fattore()
            if divisore == 0:
                perche = "divisione per zero"
                raise ErroreCalcolo(perche)
            valore /= divisore
        return valore

    def fattore(self):
        elemento = self.prendi()
        if isinstance(elemento, int):
            return elemento
        if elemento == "-":
            return -self.fattore()
        if elemento == "(":
            valore = self.espressione()
            if self.prendi() != ")":
                raise ErroreCalcolo("manca )")
            return valore
        raise ErroreCalcolo("manca un numero")

def calcola(testo):
    parser = Parser(testo)
    valore = parser.espressione()
    if parser.sbircia() is not None:
        raise ErroreCalcolo(
            "Testo inatteso "
            "dopo il calcolo")
    return valore

while True:
    try:
        riga = input()
    except EOFError:
        break
    try:
        print(riga, "=", calcola(riga))
    except ErroreCalcolo as e:
        print(riga, "-> Errore:", e)
