# AUFGABE: Der Taschenrechner
# PUNKTE: 20
# BUCH: 38
# ZIEL: Lies Rechnungen, bis die Eingabe endet. Zerleg jede in Tokens und
# rechne sie dann mit einer Funktion pro Regel aus: ausdruck (+ -),
# summand (* /), faktor (Zahl, Minus, Klammern). Melde Fehler mit deinem
# eigenen RechenFehler. Gib ganze Ergebnisse ohne .0 aus.
# EINGABE:
# 2 + 3 * 4
# (2 + 3) * 4
# -3 + 10 / 4
# 100 - 7 * (2 + 3) / 5
# 7 / (2 - 2)
# 2 * (3 + 4
# 3 $ 4
# ENDE
# ERWARTET:
# 2 + 3 * 4 = 14
# (2 + 3) * 4 = 20
# -3 + 10 / 4 = -0.5
# 100 - 7 * (2 + 3) / 5 = 93
# 7 / (2 - 2) -> Fehler: Division durch null
# 2 * (3 + 4 -> Fehler: ) fehlt
# 3 $ 4 -> Fehler: unerwartetes '$' an Stelle 3
# ENDE
# Ein Taschenrechner
class RechenFehler(Exception):
    pass


def tokens(text):
    """Zahlen und Zeichen, ohne Leerzeichen."""
    # TODO: Zahlen, + - * / ( ), Leerzeichen
    # überspringen und für alles andere einen
    # RechenFehler erheben.
    return text.split()


while True:
    try:
        zeile = input()
    except EOFError:
        break
    # TODO: Rechne die Rechnung mit ausdruck(),
    # summand() und faktor() aus und fang
    # RechenFehler ab.
    print(zeile, "->", tokens(zeile))
