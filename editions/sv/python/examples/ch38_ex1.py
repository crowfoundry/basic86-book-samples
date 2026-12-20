class RaknaFel(Exception):
    pass

def tokens(text):
    resultat = []
    tal = ""
    for pos, t in enumerate(text + " ", 1):
        if "0" <= t <= "9":
            tal += t
            continue
        if tal != "":
            resultat.append(int(tal))
            tal = ""
        if t in "+-*/()":
            resultat.append(t)
        elif t != " ":
            var = f"på plats {pos}"
            raise RaknaFel(
                f"oväntat {t!r} {var}")
    return resultat

class Tolkare:
    def __init__(self, text):
        self.delar = tokens(text) + [None]
        self.pos = 0

    def titta(self):
        return self.delar[self.pos]

    def ta(self):
        self.pos += 1
        return self.delar[self.pos - 1]

    def uttryck(self):
        varde = self.term()
        while self.titta() in ("+", "-"):
            if self.ta() == "+":
                varde += self.term()
            else:
                varde -= self.term()
        return varde

    def term(self):
        varde = self.faktor()
        while self.titta() in ("*", "/"):
            if self.ta() == "*":
                varde *= self.faktor()
                continue
            namnare = self.faktor()
            if namnare == 0:
                varfor = "division med noll"
                raise RaknaFel(varfor)
            varde /= namnare
        return varde

    def faktor(self):
        sak = self.ta()
        if isinstance(sak, int):
            return sak
        if sak == "-":
            return -self.faktor()
        if sak == "(":
            varde = self.uttryck()
            if self.ta() != ")":
                raise RaknaFel("saknar )")
            return varde
        raise RaknaFel("ett tal saknas")

def rakna_ut(text):
    tolkare = Tolkare(text)
    varde = tolkare.uttryck()
    if tolkare.titta() is not None:
        raise RaknaFel(
            "Oväntad text "
            "efter beräkningen")
    return varde

while True:
    try:
        textrad = input()
    except EOFError:
        break
    try:
        print(textrad, "=", rakna_ut(textrad))
    except RaknaFel as e:
        print(textrad, "-> Fel:", e)
