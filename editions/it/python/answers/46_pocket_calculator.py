# Una calcolatrice tascabile che legge i conti:
# prima taglia il testo in token, poi li
# calcola, una funzione per ogni regola.
class ErroreCalcolo(Exception):
    pass


def pezzi(testo):
    """Numeri e simboli, senza spazi."""
    trovati = []
    numero = ""  # le cifre del numero finora
    for i, ch in enumerate(testo):
        if "0" <= ch <= "9":
            numero += ch
            continue
        if numero != "":
            trovati.append(numero)
            numero = ""
        if ch in "+-*/()":
            trovati.append(ch)
        elif ch != " ":
            posto = f"alla posizione {i + 1}"
            raise ErroreCalcolo(
                f"{ch!r} inatteso " + posto)
    if numero != "":
        trovati.append(numero)
    return trovati


def dividi(a, b):
    if b == 0:
        perche = "divisione per zero"
        raise ErroreCalcolo(perche)
    return a / b


class Parser:
    def __init__(self, testo):
        self.pezzi = pezzi(testo)
        self.pos = 0

    def sbircia(self):
        """Il token dopo ("" alla fine)."""
        if self.pos < len(self.pezzi):
            return self.pezzi[self.pos]
        return ""

    def prendi(self):
        pezzo = self.sbircia()
        self.pos += 1
        return pezzo

    def espressione(self):
        """Termini uniti da + o -."""
        valore = self.termine()
        while self.sbircia() in ["+", "-"]:
            if self.prendi() == "+":
                valore += self.termine()
            else:
                valore -= self.termine()
        return valore

    def termine(self):
        """Fattori uniti da * o /."""
        valore = self.fattore()
        while self.sbircia() in ["*", "/"]:
            segno = self.prendi()
            destra = self.fattore()
            if segno == "*":
                valore *= destra
            else:
                valore = dividi(valore, destra)
        return valore

    def fattore(self):
        """Un numero, un meno e un fattore, o
        un'espressione fra parentesi."""
        pezzo = self.prendi()
        if pezzo == "-":
            return -self.fattore()
        if pezzo == "(":
            valore = self.espressione()
            if self.prendi() != ")":
                raise ErroreCalcolo("manca )")
            return valore
        if (pezzo != ""
                and "0" <= pezzo[0] <= "9"):
            return int(pezzo)
        raise ErroreCalcolo("manca un numero")


def calcola(testo):
    parser = Parser(testo)
    valore = parser.espressione()
    if parser.sbircia() != "":
        raise ErroreCalcolo(
            "Testo inatteso "
            "dopo il calcolo")
    return valore


while True:
    try:
        riga = input()
    except EOFError:
        break  # conti finiti
    try:
        valore = calcola(riga)
    except ErroreCalcolo as e:
        print(riga, "-> Errore:", e)
        continue
    if valore == int(valore):
        valore = int(valore)  # 93.0 diventa 93
    print(riga, "=", valore)
