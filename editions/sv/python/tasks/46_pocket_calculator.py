# UPPGIFT: Fickräknaren
# POÄNG: 20
# BOK: 38
# MÅL: Läs in uträkningar tills indatan tar slut. Klipp var och en i tokens,
# och räkna sedan ut den med en funktion per regel: uttryck (+ -), term
# (* /), faktor (tal, minus, parenteser). Rapportera fel med ett eget
# RaknaFel. Skriv ut hela resultat utan .0.
# INDATA:
# 2 + 3 * 4
# (2 + 3) * 4
# -3 + 10 / 4
# 100 - 7 * (2 + 3) / 5
# 7 / (2 - 2)
# 2 * (3 + 4
# 3 $ 4
# SLUT
# FÖRVÄNTAT:
# 2 + 3 * 4 = 14
# (2 + 3) * 4 = 20
# -3 + 10 / 4 = -0.5
# 100 - 7 * (2 + 3) / 5 = 93
# 7 / (2 - 2) -> Fel: division med noll
# 2 * (3 + 4 -> Fel: saknar )
# 3 $ 4 -> Fel: oväntat '$' på plats 3
# SLUT
# En fickräknare
class RaknaFel(Exception):
    pass


def tokens(text):
    """Tal och tecken, utan mellanslag."""
    # TODO: tal, + - * / ( ), hoppa över mellanslag,
    # och kasta RaknaFel för allt annat.
    return text.split()


while True:
    try:
        textrad = input()
    except EOFError:
        break
    # TODO: räkna ut uträkningen med uttryck(),
    # term() och faktor(), och fånga RaknaFel.
    print(textrad, "->", tokens(textrad))
