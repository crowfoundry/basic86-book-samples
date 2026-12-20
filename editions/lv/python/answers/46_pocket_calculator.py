# Kabatas kalkulators, kas lasa izteiksmes:
# vispirms sagriež tekstu gabalos, tad tos
# izrēķina, katram likumam viena funkcija.
class RekinKluda(Exception):
    pass


def gabali(teksts):
    """Skaitļi un zīmes, bez atstarpēm."""
    atrasti = []
    skaitlis = ""  # līdzšinējie skaitļa cipari
    for i, ch in enumerate(teksts):
        if "0" <= ch <= "9":
            skaitlis += ch
            continue
        if skaitlis != "":
            atrasti.append(skaitlis)
            skaitlis = ""
        if ch in "+-*/()":
            atrasti.append(ch)
        elif ch != " ":
            vieta = f"{i + 1}. vietā"
            raise RekinKluda(
                f"negaidīts {ch!r} " + vieta)
    if skaitlis != "":
        atrasti.append(skaitlis)
    return atrasti


def dalit(a, b):
    if b == 0:
        raise RekinKluda("dalīšana ar nulli")
    return a / b


class Lasitajs:
    def __init__(self, teksts):
        self.elementi = gabali(teksts)
        self.poz = 0

    def paskatit(self):
        """Nākamais gabals ("" beigās)."""
        if self.poz < len(self.elementi):
            return self.elementi[self.poz]
        return ""

    def panemt(self):
        gabals = self.paskatit()
        self.poz += 1
        return gabals

    def izteiksme(self):
        """Saskaitāmie ar + vai - starpā."""
        vertiba = self.saskaitamais()
        while self.paskatit() in ["+", "-"]:
            if self.panemt() == "+":
                vertiba += self.saskaitamais()
            else:
                vertiba -= self.saskaitamais()
        return vertiba

    def saskaitamais(self):
        """Reizinātāji ar * vai / starpā."""
        vertiba = self.reizinatajs()
        while self.paskatit() in ["*", "/"]:
            zime = self.panemt()
            otrs = self.reizinatajs()
            if zime == "*":
                vertiba *= otrs
            else:
                vertiba = dalit(vertiba, otrs)
        return vertiba

    def reizinatajs(self):
        """Skaitlis, mīnuss un reizinātājs vai
        izteiksme iekavās."""
        gabals = self.panemt()
        if gabals == "-":
            return -self.reizinatajs()
        if gabals == "(":
            vertiba = self.izteiksme()
            if self.panemt() != ")":
                raise RekinKluda("trūkst )")
            return vertiba
        if (gabals != ""
                and "0" <= gabals[0] <= "9"):
            return int(gabals)
        raise RekinKluda("trūkst skaitļa")


def aprekinat(teksts):
    lasitajs = Lasitajs(teksts)
    vertiba = lasitajs.izteiksme()
    if lasitajs.paskatit() != "":
        raise RekinKluda(
            "Negaidīts teksts "
            "pēc aprēķina")
    return vertiba


while True:
    try:
        rindina = input()
    except EOFError:
        break  # izteiksmju vairs nav
    try:
        vertiba = aprekinat(rindina)
    except RekinKluda as e:
        print(rindina, "-> Kļūda:", e)
        continue
    if vertiba == int(vertiba):
        vertiba = int(vertiba)  # 93.0 ir 93
    print(rindina, "=", vertiba)
