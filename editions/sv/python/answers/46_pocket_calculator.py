# En fickräknare som läser uträkningar:
# klipp först texten i tokens, räkna sedan
# ut dem, en funktion per regel.
class RaknaFel(Exception):
    pass


def tokens(text):
    """Tal och tecken, utan mellanslag."""
    hittade = []
    tal = ""  # siffrorna i ett tal hittills
    for i, t in enumerate(text):
        if "0" <= t <= "9":
            tal += t
            continue
        if tal != "":
            hittade.append(tal)
            tal = ""
        if t in "+-*/()":
            hittade.append(t)
        elif t != " ":
            plats = f"på plats {i + 1}"
            raise RaknaFel(
                f"oväntat {t!r} " + plats)
    if tal != "":
        hittade.append(tal)
    return hittade


def dividera(a, b):
    if b == 0:
        raise RaknaFel("division med noll")
    return a / b


class Tolkare:
    def __init__(self, text):
        self.tokens = tokens(text)
        self.pos = 0

    def titta(self):
        """Nästa token ("" i slutet)."""
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return ""

    def ta(self):
        token = self.titta()
        self.pos += 1
        return token

    def uttryck(self):
        """Termer ihop med + eller -."""
        varde = self.term()
        while self.titta() in ["+", "-"]:
            if self.ta() == "+":
                varde += self.term()
            else:
                varde -= self.term()
        return varde

    def term(self):
        """Faktorer ihop med * eller /."""
        varde = self.faktor()
        while self.titta() in ["*", "/"]:
            tecken = self.ta()
            hoger = self.faktor()
            if tecken == "*":
                varde *= hoger
            else:
                varde = dividera(varde, hoger)
        return varde

    def faktor(self):
        """Ett tal, ett minus och en faktor,
        eller ett uttryck inom parentes."""
        token = self.ta()
        if token == "-":
            return -self.faktor()
        if token == "(":
            varde = self.uttryck()
            if self.ta() != ")":
                raise RaknaFel("saknar )")
            return varde
        if (token != ""
                and "0" <= token[0] <= "9"):
            return int(token)
        raise RaknaFel("ett tal saknas")


def rakna_ut(text):
    tolkare = Tolkare(text)
    varde = tolkare.uttryck()
    if tolkare.titta() != "":
        raise RaknaFel(
            "Oväntad text "
            "efter beräkningen")
    return varde


while True:
    try:
        textrad = input()
    except EOFError:
        break  # inga fler uträkningar
    try:
        varde = rakna_ut(textrad)
    except RaknaFel as e:
        print(textrad, "-> Fel:", e)
        continue
    if varde == int(varde):
        varde = int(varde)  # 93.0 blir 93
    print(textrad, "=", varde)
