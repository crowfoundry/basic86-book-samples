# Une calculatrice de poche qui lit des
# calculs : d'abord découper le texte en
# jetons, puis les calculer, une fonction
# par règle.
class ErreurCalcul(Exception):
    pass


def jetons(texte):
    """Nombres et symboles, sans espaces."""
    trouves = []
    nombre = ""  # les chiffres déjà lus
    for i, c in enumerate(texte):
        if "0" <= c <= "9":
            nombre += c
            continue
        if nombre != "":
            trouves.append(nombre)
            nombre = ""
        if c in "+-*/()":
            trouves.append(c)
        elif c != " ":
            place = f"en position {i + 1}"
            raise ErreurCalcul(
                f"{c!r} inattendu " + place)
    if nombre != "":
        trouves.append(nombre)
    return trouves


def diviser(a, b):
    if b == 0:
        raise ErreurCalcul("division par zéro")
    return a / b


class Analyseur:
    def __init__(self, texte):
        self.jetons = jetons(texte)
        self.pos = 0

    def regarder(self):
        """Le jeton suivant ("" à la fin)."""
        if self.pos < len(self.jetons):
            return self.jetons[self.pos]
        return ""

    def prendre(self):
        jeton = self.regarder()
        self.pos += 1
        return jeton

    def expression(self):
        """Des termes reliés par + ou -."""
        valeur = self.terme()
        while self.regarder() in ["+", "-"]:
            if self.prendre() == "+":
                valeur += self.terme()
            else:
                valeur -= self.terme()
        return valeur

    def terme(self):
        """Des facteurs reliés par * ou /."""
        valeur = self.facteur()
        while self.regarder() in ["*", "/"]:
            signe = self.prendre()
            d = self.facteur()
            if signe == "*":
                valeur *= d
            else:
                valeur = diviser(valeur, d)
        return valeur

    def facteur(self):
        """Un nombre, un moins et un facteur,
        ou une expression entre parenthèses."""
        jeton = self.prendre()
        if jeton == "-":
            return -self.facteur()
        if jeton == "(":
            valeur = self.expression()
            if self.prendre() != ")":
                pourquoi = "il manque )"
                raise ErreurCalcul(pourquoi)
            return valeur
        if (jeton != ""
                and "0" <= jeton[0] <= "9"):
            return int(jeton)
        pourquoi = "il manque un nombre"
        raise ErreurCalcul(pourquoi)


def calculer(texte):
    analyseur = Analyseur(texte)
    valeur = analyseur.expression()
    if analyseur.regarder() != "":
        raise ErreurCalcul(
            "Texte inattendu "
            "après le calcul")
    return valeur


while True:
    try:
        ligne = input()
    except EOFError:
        break  # plus de calculs
    try:
        valeur = calculer(ligne)
    except ErreurCalcul as e:
        print(ligne, "-> Erreur :", e)
        continue
    if valeur == int(valeur):
        valeur = int(valeur)  # 93.0 devient 93
    print(ligne, "=", valeur)
