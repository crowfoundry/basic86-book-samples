class RechenFehler(Exception):
    pass

def tokens(text):
    ergebnis = []
    zahl = ""
    for pos, z in enumerate(text + " ", 1):
        if "0" <= z <= "9":
            zahl += z
            continue
        if zahl != "":
            ergebnis.append(int(zahl))
            zahl = ""
        if z in "+-*/()":
            ergebnis.append(z)
        elif z != " ":
            wo = f"an Stelle {pos}"
            raise RechenFehler(
                f"unerwartetes {z!r} {wo}")
    return ergebnis

class Parser:
    def __init__(self, text):
        self.eintraege = tokens(text) + [None]
        self.pos = 0

    def anschauen(self):
        return self.eintraege[self.pos]

    def nehmen(self):
        self.pos += 1
        return self.eintraege[self.pos - 1]

    def ausdruck(self):
        wert = self.summand()
        while self.anschauen() in ("+", "-"):
            if self.nehmen() == "+":
                wert += self.summand()
            else:
                wert -= self.summand()
        return wert

    def summand(self):
        wert = self.faktor()
        while self.anschauen() in ("*", "/"):
            if self.nehmen() == "*":
                wert *= self.faktor()
                continue
            teiler = self.faktor()
            if teiler == 0:
                warum = "Division durch null"
                raise RechenFehler(warum)
            wert /= teiler
        return wert

    def faktor(self):
        eintrag = self.nehmen()
        if isinstance(eintrag, int):
            return eintrag
        if eintrag == "-":
            return -self.faktor()
        if eintrag == "(":
            wert = self.ausdruck()
            if self.nehmen() != ")":
                raise RechenFehler(") fehlt")
            return wert
        raise RechenFehler("eine Zahl fehlt")

def berechne(text):
    parser = Parser(text)
    wert = parser.ausdruck()
    if parser.anschauen() is not None:
        raise RechenFehler(
            "Unerwarteter Text "
            "nach der Rechnung")
    return wert

while True:
    try:
        zeile = input()
    except EOFError:
        break
    try:
        print(zeile, "=", berechne(zeile))
    except RechenFehler as e:
        print(zeile, "-> Fehler:", e)
