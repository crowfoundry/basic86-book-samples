class RekinKluda(Exception):
    pass

def gabali(teksts):
    rezultats = []
    skaitlis = ""
    for poz, ch in enumerate(teksts + " ", 1):
        if "0" <= ch <= "9":
            skaitlis += ch
            continue
        if skaitlis != "":
            rezultats.append(int(skaitlis))
            skaitlis = ""
        if ch in "+-*/()":
            rezultats.append(ch)
        elif ch != " ":
            kur = f"{poz}. vietā"
            raise RekinKluda(
                f"negaidīts {ch!r} {kur}")
    return rezultats

class Lasitajs:
    def __init__(self, teksts):
        self.elementi = gabali(teksts) + [None]
        self.poz = 0

    def paskatit(self):
        return self.elementi[self.poz]

    def panemt(self):
        self.poz += 1
        return self.elementi[self.poz - 1]

    def izteiksme(self):
        vertiba = self.saskaitamais()
        while self.paskatit() in ("+", "-"):
            if self.panemt() == "+":
                vertiba += self.saskaitamais()
            else:
                vertiba -= self.saskaitamais()
        return vertiba

    def saskaitamais(self):
        vertiba = self.reizinatajs()
        while self.paskatit() in ("*", "/"):
            if self.panemt() == "*":
                vertiba *= self.reizinatajs()
                continue
            dalitajs = self.reizinatajs()
            if dalitajs == 0:
                kapec = "dalīšana ar nulli"
                raise RekinKluda(kapec)
            vertiba /= dalitajs
        return vertiba

    def reizinatajs(self):
        gabals = self.panemt()
        if isinstance(gabals, int):
            return gabals
        if gabals == "-":
            return -self.reizinatajs()
        if gabals == "(":
            vertiba = self.izteiksme()
            if self.panemt() != ")":
                raise RekinKluda("trūkst )")
            return vertiba
        raise RekinKluda("trūkst skaitļa")

def aprekinat(teksts):
    lasitajs = Lasitajs(teksts)
    vertiba = lasitajs.izteiksme()
    if lasitajs.paskatit() is not None:
        raise RekinKluda(
            "Negaidīts teksts "
            "pēc aprēķina")
    return vertiba

while True:
    try:
        rindina = input()
    except EOFError:
        break
    try:
        print(rindina, "=", aprekinat(rindina))
    except RekinKluda as e:
        print(rindina, "-> Kļūda:", e)
