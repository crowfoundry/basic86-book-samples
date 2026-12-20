class ErreurCalcul(Exception):
    pass

def jetons(texte):
    resultat = []
    nombre = ""
    for pos, c in enumerate(texte + " ", 1):
        if "0" <= c <= "9":
            nombre += c
            continue
        if nombre != "":
            resultat.append(int(nombre))
            nombre = ""
        if c in "+-*/()":
            resultat.append(c)
        elif c != " ":
            ou = f"en position {pos}"
            raise ErreurCalcul(
                f"{c!r} inattendu {ou}")
    return resultat

class Analyseur:
    def __init__(self, texte):
        self.elements = jetons(texte) + [None]
        self.pos = 0

    def regarder(self):
        return self.elements[self.pos]

    def prendre(self):
        self.pos += 1
        return self.elements[self.pos - 1]

    def expression(self):
        valeur = self.terme()
        while self.regarder() in ("+", "-"):
            if self.prendre() == "+":
                valeur += self.terme()
            else:
                valeur -= self.terme()
        return valeur

    def terme(self):
        valeur = self.facteur()
        while self.regarder() in ("*", "/"):
            if self.prendre() == "*":
                valeur *= self.facteur()
                continue
            diviseur = self.facteur()
            if diviseur == 0:
                pourquoi = "division par zéro"
                raise ErreurCalcul(pourquoi)
            valeur /= diviseur
        return valeur

    def facteur(self):
        element = self.prendre()
        if isinstance(element, int):
            return element
        if element == "-":
            return -self.facteur()
        if element == "(":
            valeur = self.expression()
            if self.prendre() != ")":
                pourquoi = "il manque )"
                raise ErreurCalcul(pourquoi)
            return valeur
        pourquoi = "il manque un nombre"
        raise ErreurCalcul(pourquoi)

def calculer(texte):
    analyseur = Analyseur(texte)
    valeur = analyseur.expression()
    if analyseur.regarder() is not None:
        pourquoi = (
            "Texte inattendu "
            "après le calcul")
        raise ErreurCalcul(pourquoi)
    return valeur

while True:
    try:
        ligne = input()
    except EOFError:
        break
    try:
        print(ligne, "=", calculer(ligne))
    except ErreurCalcul as e:
        print(ligne, "-> Erreur :", e)
