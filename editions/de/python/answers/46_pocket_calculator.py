# Ein Taschenrechner, der Rechnungen liest:
# erst den Text in Tokens zerlegen, dann
# ausrechnen, eine Funktion pro Regel.
class RechenFehler(Exception):
    pass


def tokens(text):
    """Zahlen und Zeichen, ohne Leerzeichen."""
    gefunden = []
    zahl = ""  # die Ziffern einer Zahl bisher
    for i, z in enumerate(text):
        if "0" <= z <= "9":
            zahl += z
            continue
        if zahl != "":
            gefunden.append(zahl)
            zahl = ""
        if z in "+-*/()":
            gefunden.append(z)
        elif z != " ":
            stelle = f"an Stelle {i + 1}"
            was = f"unerwartetes {z!r} "
            raise RechenFehler(was + stelle)
    if zahl != "":
        gefunden.append(zahl)
    return gefunden


def teilen(a, b):
    if b == 0:
        raise RechenFehler(
            "Division durch null")
    return a / b


class Parser:
    def __init__(self, text):
        self.tokens = tokens(text)
        self.pos = 0

    def anschauen(self):
        """Das nächste Token ("" am Ende)."""
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return ""

    def nehmen(self):
        token = self.anschauen()
        self.pos += 1
        return token

    def ausdruck(self):
        """Summanden mit + oder -."""
        wert = self.summand()
        while self.anschauen() in ["+", "-"]:
            if self.nehmen() == "+":
                wert += self.summand()
            else:
                wert -= self.summand()
        return wert

    def summand(self):
        """Faktoren, verbunden mit * oder /."""
        wert = self.faktor()
        while self.anschauen() in ["*", "/"]:
            zeichen = self.nehmen()
            rechts = self.faktor()
            if zeichen == "*":
                wert *= rechts
            else:
                wert = teilen(wert, rechts)
        return wert

    def faktor(self):
        """Eine Zahl, ein Minus und ein Faktor
        oder ein Ausdruck in Klammern."""
        token = self.nehmen()
        if token == "-":
            return -self.faktor()
        if token == "(":
            wert = self.ausdruck()
            if self.nehmen() != ")":
                raise RechenFehler(") fehlt")
            return wert
        if (token != ""
                and "0" <= token[0] <= "9"):
            return int(token)
        raise RechenFehler("eine Zahl fehlt")


def berechne(text):
    parser = Parser(text)
    wert = parser.ausdruck()
    if parser.anschauen() != "":
        raise RechenFehler(
            "Unerwarteter Text "
            "nach der Rechnung")
    return wert


while True:
    try:
        zeile = input()
    except EOFError:
        break  # keine Rechnungen mehr
    try:
        wert = berechne(zeile)
    except RechenFehler as e:
        print(zeile, "-> Fehler:", e)
        continue
    if wert == int(wert):
        wert = int(wert)  # 93.0 wird zu 93
    print(zeile, "=", wert)
